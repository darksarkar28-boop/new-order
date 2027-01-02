"""Single-GPU CFG with original static camera conditioning, bounded FP32 convs."""
import ast
from pathlib import Path
BASE='cosmos_predict2/_src/predict2/'
LA=BASE+'models/video2world_model_rectified_flow_warp_ref_LA.py'
NET=BASE+'networks/minimal_v4_dit_warp_ref_LA.py'
CAM=BASE+'networks/camera_net.py'
MODEL=BASE+'models/video2world_model_rectified_flow_warp_ref.py'
def replace(s,a,b):
    assert s.count(a)==1,(a[:85],s.count(a))
    return s.replace(a,b)

def patch(root):
    root=Path(root)
    p=root/LA;s=p.read_text()
    start=s.index('            # Condition tensors are finalized on GPU0;')
    end=s.index('\n        return velocity_fn',start)
    s=s[:start]+'''            # Serial CFG: no concurrent CUDA workers or second denoiser.
            import time
            from torch.nn.attention import sdpa_kernel, SDPBackend
            assert not self.training and not self.net.is_context_parallel_enabled
            assert self.precision==torch.float16 and torch.cuda.device_count()==2
            wan=self.tokenizer.model
            assert str(wan.device)=="cuda:1" and wan.dtype==torch.float32
            torch.backends.cudnn.benchmark=False
            self.net.to("cuda:0").eval()
            self.net.camera_net.float()
            for p in self.net.parameters():
                assert p.device==torch.device("cuda:0") and p.dtype in (torch.float16,torch.float32)
            assert all(b.device==torch.device("cuda:0") for b in self.net.buffers())
            assert len(self.net.blocks)==28
            print("SEOUL_SERIAL_CFG_RESIDENT",sum(p.numel()*p.element_size() for p in self.net.parameters()),torch.cuda.mem_get_info(0),flush=True)
            def velocity_fn(noise: torch.Tensor, noise_x: torch.Tensor, timestep: torch.Tensor) -> torch.Tensor:
                start=time.perf_counter()
                with torch.cuda.device(0),torch.inference_mode(),sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
                    cond_v=self.denoise(noise,noise_x,timestep,condition,seoul_branch_net=self.net)
                    print("SEOUL_SERIAL_COND_DONE",time.perf_counter()-start,flush=True)
                    uncond_v=self.denoise(noise,noise_x,timestep,uncondition,seoul_branch_net=self.net)
                torch.cuda.synchronize(0)
                assert cond_v.device==uncond_v.device==noise_x.device
                assert torch.isfinite(cond_v).all() and torch.isfinite(uncond_v).all()
                velocity_pred=uncond_v+guidance*(cond_v-uncond_v)
                print("SEOUL_SERIAL_CFG_PAIRED_SECONDS",time.perf_counter()-start,flush=True)
                return velocity_pred
''' + s[end:]
    ast.parse(s);p.write_text(s)
    # Preserve native temporal pooling and all learned parameters. Split along
    # B/T with multiples of four: neither temporal mean straddles a chunk edge.
    p=root/CAM;s=p.read_text()
    s=replace(s,'    def forward(self, raymap: torch.Tensor) -> torch.Tensor:', '    def _seoul_reference_forward(self, raymap: torch.Tensor) -> torch.Tensor:')
    s += '''
    def forward(self, raymap: torch.Tensor) -> torch.Tensor:
        assert not self.training and not torch.is_grad_enabled()
        assert raymap.ndim == 5
        batch,frames,channels,height,width=raymap.shape
        assert frames>0 and height%self.downscale_coef==width%self.downscale_coef==0
        assert all(p.dtype==torch.float32 and p.device==raymap.device for p in self.parameters())
        result_batches=[]
        with torch.amp.autocast("cuda",enabled=False),torch.backends.cudnn.flags(enabled=False,benchmark=False):
            for b in range(batch):
                segments=[]
                for start in range(0,frames,4):
                    part=raymap[b,start:start+4].float().contiguous()
                    n=part.shape[0]
                    x=self.pixel_unshuffle(part)
                    x=self.encode_first(x)
                    x,n=self._pairwise_temporal_mean(x,1,n)
                    x=self.encode_second(x)
                    x,n=self._pairwise_temporal_mean(x,1,n)
                    x=self.final_proj(x)
                    segments.append(x)
                result_batches.append(torch.cat(segments,dim=0))
            x=torch.stack(result_batches,dim=0).permute(0,2,1,3,4).contiguous()
            x=self.camera_proj(x)
            x=x.permute(0,2,3,4,1)*self.scale
        assert torch.isfinite(x).all().item()
        return x

def seoul_static_camera(net,extrinsics,intrinsics,video_size,dtype):
    # The official CameraNet depends only on camera matrices, not x_t or t.
    # Cache exact FP32 matrix bytes, shapes, target device and token dtype.
    # Cache raw embedding before masks are applied. Preserve distinct CFG inputs.
    import time
    assert not net.training and not torch.is_grad_enabled()
    assert extrinsics.device==intrinsics.device==next(net.parameters()).device
    def key_of(t):
        a=t.detach().to(device="cpu",dtype=torch.float32).contiguous()
        return tuple(a.shape),a.numpy().tobytes()
    key=(key_of(extrinsics),key_of(intrinsics),tuple(video_size),str(dtype),str(extrinsics.device))
    cache=getattr(net,"_seoul_static_cache",None)
    if cache is None:
        cache={}
        net._seoul_static_cache=cache
        # Check original and chunked numerical equivalence using loaded weights
        # on real camera module, different odd frame counts, including B>1.
        with torch.amp.autocast("cuda",enabled=False),torch.backends.cudnn.flags(enabled=False,benchmark=False):
            for frames in (1,5,9):
                sample=torch.linspace(-1,1,2*frames*6*32*64,device=extrinsics.device,dtype=torch.float32).reshape(2,frames,6,32,64)
                baseline=net._seoul_reference_forward(sample)
                actual=net(sample)
                torch.testing.assert_close(actual,baseline,rtol=2e-4,atol=2e-4)
                print("SEOUL_CAMERA_MICROBATCH_PARITY",frames,tuple(actual.shape),float((actual-baseline).abs().max()),flush=True)
    if key in cache:
        return cache[key].to(device=extrinsics.device,non_blocking=False)
    st=time.perf_counter()
    torch.cuda.synchronize(extrinsics.device)
    ray=generate_raymap(extrinsics,intrinsics,video_size)
    torch.cuda.synchronize(extrinsics.device)
    assert ray.is_contiguous() and torch.isfinite(ray).all().item()
    print("SEOUL_CAMERA_ACTUAL_INPUT",tuple(ray.shape),str(ray.dtype),str(ray.device),ray.numel(),flush=True)
    emb=net(ray.to(dtype=dtype))  # Preserve original initial target cast.
    torch.cuda.synchronize(extrinsics.device)
    # Casting to original token precision makes the addition/masks unchanged.
    emb=emb.to(dtype=dtype)
    assert torch.isfinite(emb).all().item()
    print("SEOUL_CAMERA_ACTUAL_PASS",tuple(emb.shape),time.perf_counter()-st,flush=True)
    if len(cache)>=6: cache.pop(next(iter(cache)))
    cache[key]=emb.detach().to("cpu",copy=True)
    return emb
'''
    ast.parse(s);p.write_text(s)
    p=root/NET;s=p.read_text()
    s=replace(s,'''            main_raymap = generate_raymap(
                main_extrinsics_B_T_3_4, main_intrinsics_B_T_3_3, self.video_size
            )
            main_cam_emb = self.camera_net(main_raymap.to(dtype=x_B_T_H_W_D.dtype))''','''            from cosmos_predict2._src.predict2.networks.camera_net import seoul_static_camera
            main_cam_emb = seoul_static_camera(self.camera_net,main_extrinsics_B_T_3_4,main_intrinsics_B_T_3_3,self.video_size,x_B_T_H_W_D.dtype)''')
    for kind,token in [('la','la_tokens'),('ref','ref_tokens')]:
        batch,frames=('B_la','N_la') if kind=='la' else ('B_ref_cam','N_ref_cam')
        s=replace(s,f'''                {kind}_raymap = generate_raymap(
                    {kind}_extrinsics_B_N_3_4.reshape({batch} * {frames}, 1, 3, 4),
                    {kind}_intrinsics_B_N_3_3.reshape({batch} * {frames}, 1, 3, 3),
                    self.video_size,
                )
                {kind}_cam_emb = self.camera_net({kind}_raymap.to(dtype={token}.dtype))''',
            f'''                from cosmos_predict2._src.predict2.networks.camera_net import seoul_static_camera
                {kind}_cam_emb = seoul_static_camera(self.camera_net,{kind}_extrinsics_B_N_3_4.reshape({batch} * {frames}, 1, 3, 4),
                    {kind}_intrinsics_B_N_3_3.reshape({batch} * {frames}, 1, 3, 3),self.video_size,{token}.dtype)''')
    ast.parse(s);p.write_text(s)
    p=root/MODEL;s=p.read_text()
    s=replace(s,'                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)', '''                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)
                if (step_idx+1)%3==0 or step_idx==0:
                    import os
                    from pathlib import Path
                    ck=Path("/kaggle/working/seoul_camera_serial/private_latents")
                    ck.mkdir(parents=True,exist_ok=True)
                    temporary=ck/"latest.tmp"
                    with temporary.open("wb") as f:
                        torch.save({"step":step_idx+1,"latents":latents.detach().cpu(),"noise":noise.detach().cpu(),"generator_state":seed_g.get_state().cpu(),"timesteps":timesteps.detach().cpu()},f)
                        f.flush();os.fsync(f.fileno())
                    os.replace(temporary,ck/"latest.pt")
                    print("SEOUL_PRIVATE_LATENT_CHECKPOINT",step_idx+1,flush=True)''')
    # Wan remains resident on GPU1 throughout serial CFG, existing final restore harmless.
    s=replace(s,'        self.net.to("cpu")\n        gc.collect()', '        self.net.camera_net._seoul_static_cache={}\n        self.net.to("cpu")\n        gc.collect()')
    ast.parse(s);p.write_text(s)
    print("SEOUL_SERIAL_CAMERA_PATCH_STATIC_OK",flush=True)
if __name__=='__main__':
    import sys
    patch(sys.argv[1])
