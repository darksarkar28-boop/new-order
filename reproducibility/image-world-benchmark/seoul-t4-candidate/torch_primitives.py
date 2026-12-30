"""Explicit candidate PyTorch replacements for Seoul inference on sm75.
Not Transformer Engine or FlashAttention; no availability spoofing.
"""
import torch
from torch import nn

class TorchRMSNorm(nn.Module):
    def __init__(self, normalized_shape, eps=1e-6, *, device=None, dtype=None):
        super().__init__()
        self.shape = (normalized_shape,) if isinstance(normalized_shape, int) else tuple(normalized_shape)
        self.eps = eps
        self.weight = nn.Parameter(torch.ones(self.shape, device=device, dtype=dtype))

    def reset_parameters(self):
        nn.init.ones_(self.weight)

    def forward(self, x):
        if x.shape[-len(self.shape):] != self.shape: raise ValueError("normalization shape mismatch")
        axes = tuple(range(-len(self.shape), 0))
        f = x.float()
        return (f * torch.rsqrt(f.square().mean(axes,keepdim=True)+self.eps) * self.weight.float()).to(x.dtype)

def apply_rotary_pos_emb(t, freqs, tensor_format="sbhd", fused=False):
    """Explicit unfused math; accepts upstream shared/per-batch flattened frequency shape."""
    if tensor_format not in ("sbhd","bshd"): raise ValueError(tensor_format)
    z=t.transpose(0,1) if tensor_format == "bshd" else t
    if z.ndim!=4 or freqs.ndim!=4 or freqs.shape[0]!=z.shape[0] or freqs.shape[1:3]!=(1,1):
        raise ValueError((z.shape,freqs.shape))
    d=freqs.shape[-1]
    if d%2 or not 0<d<=z.shape[-1]: raise ValueError(d)
    f=freqs.to(z.device,torch.float32)
    a=z[...,:d].float()
    left,right=a.chunk(2,dim=-1)
    r=(a*f.cos()+torch.cat((-right,left),dim=-1)*f.sin()).to(z.dtype)
    result=torch.cat((r,z[...,d:]),dim=-1)
    return result.transpose(0,1) if tensor_format == "bshd" else result

def verify(device="cpu"):
    torch.manual_seed(42)
    for dtype in (torch.float32,torch.float16):
        z=torch.randn(7,2,3,16,device=device,dtype=dtype)
        norm=TorchRMSNorm(16,device=device,dtype=dtype)
        torch.testing.assert_close(norm(z),torch.nn.functional.rms_norm(z.float(),(16,),norm.weight.float(),eps=norm.eps).to(dtype))
        assert list(norm.state_dict())==["weight"]
        angles=torch.randn(7,1,1,6,device=device)
        f=torch.cat([angles,angles],-1)
        observed=apply_rotary_pos_emb(z,f)
        ref=torch.view_as_complex(torch.stack((z[...,:6].float(),z[...,6:12].float()),-1).contiguous())*torch.polar(torch.ones_like(angles),angles)
        ref=torch.cat((ref.real,ref.imag,z[...,12:].float()),-1).to(dtype)
        torch.testing.assert_close(observed,ref,rtol=2e-3,atol=2e-3)
        torch.testing.assert_close(apply_rotary_pos_emb(z.transpose(0,1),f,"bshd"),ref.transpose(0,1),rtol=2e-3,atol=2e-3)
        assert observed.isfinite().all()
    print("TORCH_PRIMITIVES_REFERENCE_OK",device)
if __name__=="__main__": verify()
