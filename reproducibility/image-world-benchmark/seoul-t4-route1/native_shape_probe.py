# Exact bounded synthetic GPU probe executed interactively on Kaggle.
import torch, time, json, concurrent.futures
from pathlib import Path
from torch.nn.attention import sdpa_kernel, SDPBackend
import torch.nn.functional as F
assert torch.cuda.device_count()==2 and all(torch.cuda.get_device_capability(i)==(7,5) for i in range(2))
S,H,D=91520,16,128
rows=[]
def save(x):
    rows.append(x); print('ROUTE1_PROBE',json.dumps(x),flush=True)
    Path('/kaggle/working/seoul_route1_probe/results.json').write_text(json.dumps(rows,indent=2))
save(dict(torch=torch.__version__,gpus=[torch.cuda.get_device_name(i) for i in range(2)],tokens=S,heads=H,head_dim=D,scope='synthetic kernel diagnostic, no trained DiT or video'))
# Use BSHD underlying storage like actual source rearrange, with reserve for weight footprint.
qkv=[]; reserves=[]
for i in range(2):
    dev=f'cuda:{i}'
    reserves.append(torch.empty(4119827119,dtype=torch.uint8,device=dev))
    gen=torch.Generator(device=dev).manual_seed(42)
    qkv.append(tuple(torch.randn((1,S,H,D),device=dev,dtype=torch.float16,generator=gen).transpose(1,2) for _ in range(3)))
    torch.cuda.synchronize(i)
def run(i):
    with torch.inference_mode(),torch.cuda.device(i):
        q,k,v=qkv[i]; torch.cuda.reset_peak_memory_stats(i); torch.cuda.synchronize(i); t=time.perf_counter()
        y=F.scaled_dot_product_attention(q,k,v)
        torch.cuda.synchronize(i); dt=time.perf_counter()-t
        assert y.dtype==torch.float16 and torch.isfinite(y).all().item()
        sample=y[:,:,::30507,:].float().cpu()
        return dict(gpu=i,seconds=dt,peak_gib=torch.cuda.max_memory_allocated(i)/2**30,dtype=str(y.dtype),q_shape=list(q.shape),q_stride=list(q.stride())),sample
with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
    assert not torch.backends.cuda.math_sdp_enabled()
    serial=[]; samples=[]
    for i in range(2):
        result,sample=run(i);serial.append(result);samples.append(sample);save(dict(stage='serial',**result))
    t=time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:
        pair=list(e.map(run,(0,1)))
    batched=time.perf_counter()-t
    for i,(result,out) in enumerate(pair):
        torch.testing.assert_close(out,samples[i],atol=0.002,rtol=0.002)
        save(dict(stage='parallel',sample_max_abs=float((out-samples[i]).abs().max()),**result))
    save(dict(stage='parallel_wall',seconds=batched,serial_sum=sum(x['seconds'] for x in serial),sample_parity_pass=True))
print('ROUTE1_PROBE_COMPLETE',flush=True)
