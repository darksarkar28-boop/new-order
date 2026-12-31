"""Experimental source-derived dual T4 routing. No new checkpoint or shape/sampling changes."""
from pathlib import Path
import hashlib, inspect, types, time
import torch
from direct3d.models.sparse_dit import SparseDiT, calc_window_partition
EXPECTED_SOURCE_SHA='ff4fb6fe11d2949938aace7d2e7d7da99347b100b673e471efebc6d9601ea829'
def _move_partition(partition, device):
    fwd,bwd,lengths=partition
    return fwd.to(device),bwd.to(device),lengths

def _dual_forward(self, x, index, layout, t, cond, *, return_camera=False):
    if return_camera:
        raise ValueError('Geometry refinement only, no camera prediction requested.')
    d0,d1=self._dual_devices
    assert all(z.device==d0 for z in (x,index,t,cond))
    x,t=x.to(cond.dtype),t.to(cond.dtype)
    first_trace=not self._dual_telemetry.get('first_forward_complete',False)
    if first_trace:
        e0a,e0b,e1a,e1b=(torch.cuda.Event(enable_timing=True) for _ in range(4))
        e0a.record(torch.cuda.current_stream(d0))
    with torch.cuda.device(d0):
        t=self.t_embedder(t*self.time_factor)
        s=self.x_embedder(x)
        c=t
        window0=calc_window_partition(index,self.window_size,0)
        window1=calc_window_partition(index,self.window_size,self.shift_window)
    skip_value_list=[]
    for layer,block in enumerate(self.blocks):
        if layer==self._dual_split:
            if first_trace:e0b.record(torch.cuda.current_stream(d0))
            s=s.to(d1);c=c.to(d1);cond=cond.to(d1);index=index.to(d1)
            window0=_move_partition(window0,d1);window1=_move_partition(window1,d1)
            if first_trace:e1a.record(torch.cuda.current_stream(d1))
        d=d0 if layer<self._dual_split else d1
        with torch.cuda.device(d):
            skip_value=None if layer<=self.depth//2 else skip_value_list.pop().to(d)
            s=block(s,c,cond,index,layout,skip_value=skip_value,window_size=self.window_size,window_cache=(window0,window1))
            if layer<self.depth//2:skip_value_list.append(s)
        del skip_value
    assert len(skip_value_list)==1, 'Original even-depth skip stack changed'
    del skip_value_list
    with torch.cuda.device(d1):
        x=x.to(d1).reshape(-1,self.patch_size**3,self.in_channels)
        x=self.decoder(x,s,index,window_cache=(window0,window1),window_size=self.window_size).squeeze(-1)
        sdf=x.clamp(-1.0,1.0).to(cond.dtype)
        if first_trace:e1b.record(torch.cuda.current_stream(d1))
    result=sdf.to(d0)
    if first_trace:
        e0b.synchronize();e1b.synchronize()
        self._dual_telemetry.update(first_forward_complete=True,
            cuda0_stage_ms=float(e0a.elapsed_time(e0b)),cuda1_stage_ms=float(e1a.elapsed_time(e1b)),
            first_peak_allocated_bytes=[torch.cuda.max_memory_allocated(d) for d in (d0,d1)])
    return result

def _finite_tensor(x,where,device):
    if not isinstance(x,torch.Tensor) or x.device!=device or not bool(torch.isfinite(x).all()):
        raise FloatingPointError('Non-finite or wrong-device tensor: '+where)

def _encoder_on_second(self,pixels,image_size):
    model=self._denoisers[512][1]
    d0,d1=model._dual_devices
    with torch.cuda.device(d1):
        self._encoder.to(d1)
        try:
            start=torch.cuda.Event(enable_timing=True);end=torch.cuda.Event(enable_timing=True)
            start.record()
            with torch.autocast('cuda',dtype=self.dtype):
                ctx=self._encoder(pixels,image_size)
            _finite_tensor(ctx,'DINOv3 context',d1);end.record();end.synchronize()
            model._dual_telemetry.update(encoder_device=str(d1),encoder_ms=float(start.elapsed_time(end)),encoder_shape=list(ctx.shape),encoder_dtype=str(ctx.dtype))
            return ctx.to(d0)
        finally:
            self._encoder.cpu()
            torch.cuda.empty_cache()

def install_two_device_geometry(pipeline):
    assert pipeline._stages==(512,) and set(pipeline._denoisers)=={512} and pipeline._texture_stage is None
    assert torch.cuda.device_count()==2 and all(torch.cuda.get_device_capability(i)==(7,5) for i in (0,1))
    assert hashlib.sha256(Path(inspect.getsourcefile(SparseDiT)).read_bytes()).hexdigest()==EXPECTED_SOURCE_SHA
    model=pipeline._denoisers[512][1]
    assert type(model) is SparseDiT and len(model.blocks)==model.depth and model.depth%2==0 and model.depth>=4
    assert all(p.device.type=='cpu' for p in model.parameters()),'Load on CPU before splitting; never put a full DiT on one T4.'
    original_dtype={str(p.dtype) for p in model.parameters()}
    assert original_dtype=={'torch.float16'},original_dtype
    d0,d1=torch.device('cuda:0'),torch.device('cuda:1')
    split=model.depth//2+1
    assert 0<split<model.depth
    model.x_embedder.to(d0);model.t_embedder.to(d0)
    for i,b in enumerate(model.blocks):b.to(d0 if i<split else d1)
    model.decoder.to(d1)
    if model.cam_decoder is not None:
        model.cam_decoder.to(d1)
        model.cam_token=torch.nn.Parameter(model.cam_token.detach().to(d1),requires_grad=False)
    counts=[0,0];bytes_=[0,0]
    for name,p in list(model.named_parameters())+list(model.named_buffers()):
        if name.startswith(('x_embedder.','t_embedder.')):expected=d0
        elif name.startswith('blocks.'):expected=d0 if int(name.split('.')[1])<split else d1
        elif name.startswith(('decoder.','cam_decoder.')) or name=='cam_token':expected=d1
        else:raise RuntimeError('Unmapped checkpoint tensor '+name)
        assert p.device==expected,(name,p.device,expected)
        counts[expected.index]+=p.numel();bytes_[expected.index]+=p.numel()*p.element_size()
    assert min(counts)>0
    model._dual_devices=(d0,d1);model._dual_split=split
    model._dual_telemetry={'first_forward_complete':False,'forward_count':0,'block_calls':[0,0],'decoder_calls':0}
    model.forward=types.MethodType(_dual_forward,model)
    def hook_for(i):
        device=d0 if i<split else d1
        def hook(_m,_args,out):
            _finite_tensor(out,'SparseDiT block '+str(i),device)
            model._dual_telemetry['block_calls'][device.index]+=1
        return hook
    for i,b in enumerate(model.blocks):b.register_forward_hook(hook_for(i))
    def decoder_hook(_m,_args,out):
        _finite_tensor(out,'raw decoder output before upstream clamp',d1)
        model._dual_telemetry['decoder_calls']+=1
    def model_hook(_m,_args,out):
        _finite_tensor(out,'DiT returned SDF prediction',d0)
        model._dual_telemetry['forward_count']+=1
    model.decoder.register_forward_hook(decoder_hook);model.register_forward_hook(model_hook)
    pipeline.device=d0  # no pipeline.to(): would relocate all weights to one card
    pipeline._encode_image=types.MethodType(_encoder_on_second,pipeline)
    assert all(p.device.type=='cpu' for p in pipeline._encoder.parameters())
    for d in (d0,d1):
        with torch.cuda.device(d):torch.cuda.synchronize();torch.cuda.empty_cache()
    return dict(depth=model.depth,split_index=split,stage_blocks=[split,model.depth-split],parameter_buffer_elements=counts,parameter_buffer_bytes=bytes_,camera_head_present=model.cam_decoder is not None,encoder_device='cuda:1',sampler_and_native_mc_device='cuda:0',model_parallel='contiguous sequential stages, not data parallel')
def reset_telemetry(pipeline):
    m=pipeline._denoisers[512][1]
    m._dual_telemetry={'first_forward_complete':False,'forward_count':0,'block_calls':[0,0],'decoder_calls':0}
    for d in m._dual_devices:
        with torch.cuda.device(d):torch.cuda.synchronize();torch.cuda.empty_cache();torch.cuda.reset_peak_memory_stats(d)
def finish_telemetry(pipeline,steps):
    m=pipeline._denoisers[512][1];r=dict(m._dual_telemetry);expected=2*steps
    assert r['first_forward_complete'] and min(r['cuda0_stage_ms'],r['cuda1_stage_ms'])>0
    # Original SDF sample_x0 always does both conditional and unconditional calls for CFG>1.
    assert r['forward_count']==expected and r['decoder_calls']==expected,r
    assert r['block_calls']==[m._dual_split*expected,(m.depth-m._dual_split)*expected],r
    assert r['encoder_device']=='cuda:1' and r['encoder_ms']>0,r
    r['peak_allocated_bytes']=[torch.cuda.max_memory_allocated(d) for d in m._dual_devices]
    r['peak_reserved_bytes']=[torch.cuda.max_memory_reserved(d) for d in m._dual_devices]
    return r
