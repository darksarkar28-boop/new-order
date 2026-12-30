"""Read only the recovered attempt-8 log. No GPU allocation or model inference."""
import json, re, statistics, sys
from pathlib import Path
def audit(path):
    s=Path(path).read_text(errors='replace')
    attention = re.findall(r'SEOUL_STRICT_SDPA_PROFILE \(1, 16, 91520, 128\) \(1, 16, (91520|512), 128\) (torch\.\w+) ([\d.]+)',s)
    full=[float(t) for n,d,t in attention if n=='91520']
    cross=[float(t) for n,d,t in attention if n=='512']
    assert len(full)==len(cross)==56 and all(d=='torch.float16' for n,d,t in attention)
    matched=re.search(r'SEOUL_DUAL_CFG_PAIRED_SECONDS ([\d.]+)',s)
    assert matched
    pair=float(matched.group(1))
    assert 'SEOUL_DENOISE_STEP 1 memory' in s
    assert 'SEOUL_RESIDENT_PROBE_COMPLETE_NO_VIDEO' in s
    N=91520; D=2048; L=28
    dense_flops=4*N*N*D*L
    # 2*N*P is a rough upper estimate of matmul work; not all parameters
    # operate at all video tokens. This is not a kernel instruction counter.
    rough_flops=dense_flops+2*N*2.06e9
    return dict(full_attention_calls=len(full),cross_attention_calls=len(cross),
                observed_dtype='torch.float16',
                self_attention_min_s=min(full),self_attention_median_s=statistics.median(full),
                self_attention_max_s=max(full),cross_attention_median_s=statistics.median(cross),
                paired_CFG_seconds=pair,attention_flops_per_branch=dense_flops,
                rough_total_flops_per_branch=rough_flops,
                rough_effective_TFLOPS=rough_flops/pair/1e12,
                original_70_step_projection_hours=70*pair/3600,
                tensor_core_hardware_instruction_count='unmeasured',
                conclusion='Measured FP16 tensors; low effective throughput alone does not prove FP32 execution or fallback.')
if __name__=='__main__': print(json.dumps(audit(sys.argv[1]),indent=2))
