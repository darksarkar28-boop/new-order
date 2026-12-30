"""Bounded actual GPU diagnostic: known native-shape synthetic attention, no Seoul video.
Needs both T4s, torch 2.11 CUDA compatible. Run only when no other session is active.
"""
import json, subprocess, time, concurrent.futures, torch
from torch.nn.attention import sdpa_kernel, SDPBackend
from torch.profiler import profile, ProfilerActivity
N,H,D=91520,16,128
def power_snapshot():
    p=subprocess.run(['nvidia-smi','--query-gpu=index,name,clocks.sm,clocks.mem,power.draw,temperature.gpu,utilization.gpu,memory.used','--format=csv,noheader,nounits'],capture_output=True,text=True)
    return p.stdout.strip().splitlines() if p.returncode==0 else []
def main():
    assert torch.cuda.device_count()==2 and all(torch.cuda.get_device_capability(i)==(7,5) for i in range(2))
    samples=[]; reserve=[]; records=[]
    for i in range(2):
        with torch.cuda.device(i):
            reserve.append(torch.empty(4119827119,device=f'cuda:{i}',dtype=torch.uint8))
            gen=torch.Generator(device=f'cuda:{i}').manual_seed(42)
            qkv=tuple(torch.randn((1,N,H,D),generator=gen,dtype=torch.float16,device=f'cuda:{i}').transpose(1,2) for _ in range(3))
            samples.append(qkv)
    def run(i):
        with torch.cuda.device(i),torch.inference_mode():
            q,k,v=samples[i]
            assert q.dtype==k.dtype==v.dtype==torch.float16
            assert not torch.backends.cuda.math_sdp_enabled() and torch.backends.cuda.mem_efficient_sdp_enabled()
            torch.cuda.synchronize(i); st=time.perf_counter()
            y=torch.nn.functional.scaled_dot_product_attention(q,k,v)
            torch.cuda.synchronize(i); seconds=time.perf_counter()-st
            assert y.isfinite().all()
            return dict(gpu=i,seconds=seconds,q_shape=list(q.shape),q_stride=list(q.stride()),dtype=str(q.dtype))
    with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
        # Warm up and measure separately to avoid global profiler/thread interactions.
        for i in range(2):
            run(i); records.append(dict(mode='serial',**run(i)))
        for i in range(2):
            with profile(activities=[ProfilerActivity.CPU,ProfilerActivity.CUDA],record_shapes=False,profile_memory=False) as prof:
                measured=run(i)
            cuda=[e.name for e in prof.events() if str(e.device_type).endswith('CUDA')]
            records.append(dict(mode='profile',**measured,kernel_names=sorted(set(cuda))))
        st=time.perf_counter()
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            records.extend(dict(mode='parallel',**v) for v in pool.map(run,(0,1)))
        wall=time.perf_counter()-st
    print(json.dumps(dict(precision='float16',strict_backend='EFFICIENT_ATTENTION',scope='synthetic only',
        parallel_wall_seconds=wall,gpu_metrics=power_snapshot(),records=records,
        caveat='Kernel names identify dispatch, not exact hardware tensor instruction counters. No model or full-step speed claim.'),indent=2))
if __name__=='__main__':main()
