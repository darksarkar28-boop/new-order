"""First-step-only two independent resident DiT CFG branches.
Applies after resident_patch.py. Keeps original CFG arithmetic and timestep,
original weights, safety and input pipeline. No claims of full-video parity.
"""
import ast
from pathlib import Path
from resident_patch import replace
BASE='cosmos_predict2/_src/predict2/'
LA=BASE+'models/video2world_model_rectified_flow_warp_ref_LA.py'
DIT=BASE+'networks/minimal_v4_dit.py'

def patch(root):
    root=Path(root)
    p=root/LA;s=p.read_text()
    s=replace(s,'''        condition: Text2WorldCondition,
    ) -> DenoisePrediction:
        """Denoise with warped video, reference image, and LA frame conditioning.''','''        condition: Text2WorldCondition,
        *, seoul_branch_net=None,
    ) -> DenoisePrediction:
        """Denoise with warped video, reference image, and LA frame conditioning.''')
    s=replace(s,'''        net_output_B_C_T_H_W = self.net(
            x_B_C_T_H_W=xt_B_C_T_H_W.to(**self.tensor_kwargs),
            timesteps_B_T=timesteps_B_T,
            **condition_dict,
        ).float()''','''        if seoul_branch_net is None:
            net_output_B_C_T_H_W = self.net(
                x_B_C_T_H_W=xt_B_C_T_H_W.to(**self.tensor_kwargs),
                timesteps_B_T=timesteps_B_T,
                **condition_dict,
            ).float()
        else:
            target=next(seoul_branch_net.parameters()).device
            caller=xt_B_C_T_H_W.device
            def move(value):
                if isinstance(value,torch.Tensor): return value.to(target,non_blocking=False)
                if isinstance(value,dict): return {k:move(v) for k,v in value.items()}
                if isinstance(value,tuple): return tuple(move(v) for v in value)
                if isinstance(value,list): return [move(v) for v in value]
                return value
            with torch.cuda.device(target),torch.autocast("cuda",dtype=torch.float16,cache_enabled=False):
                out=seoul_branch_net(
                    x_B_C_T_H_W=xt_B_C_T_H_W.to(device=target,dtype=self.precision),
                    timesteps_B_T=move(timesteps_B_T), **move(condition_dict),
                ).float()
                torch.cuda.synchronize(target)
            net_output_B_C_T_H_W=out.to(caller,non_blocking=False)''')
    before='''        else:
            def velocity_fn(noise: torch.Tensor, noise_x: torch.Tensor, timestep: torch.Tensor) -> torch.Tensor:
                cond_v = self.denoise(noise, noise_x, timestep, condition)
                uncond_v = self.denoise(noise, noise_x, timestep, uncondition)
                velocity_pred = uncond_v + guidance * (cond_v - uncond_v)
                return velocity_pred'''
    after='''        else:
            # Condition tensors are finalized on GPU0; original VAE is idle on GPU1.
            # Device-only staging outside denoising, not per layer or per step.
            import copy, time
            from concurrent.futures import ThreadPoolExecutor
            from torch.nn.attention import sdpa_kernel, SDPBackend
            assert not self.training and not self.net.is_context_parallel_enabled
            assert self.precision==torch.float16 and torch.cuda.device_count()==2
            wan=self.tokenizer.model
            assert str(wan.device)=="cuda:1" and wan.dtype==torch.float32
            # Diagnostic terminates after step 1. Host cache remains untouched and
            # VAE has no consumers until decoder would run; no video may be written.
            wan.model.to("cpu")
            torch.cuda.empty_cache()
            # Copy only the learned net, not the guardrails, VAE, scheduler or encoder.
            # Copy while large blocks are on host, then place each on target GPU.
            net1=copy.deepcopy(self.net).to("cuda:1").eval()
            self.net.to("cuda:0")
            for j,net in enumerate((self.net,net1)):
                assert all(p.device==torch.device(f"cuda:{j}") and p.dtype in (torch.float16,torch.float32) for p in net.parameters())
                print("SEOUL_DUAL_CFG_RESIDENT",j,sum(p.numel()*p.element_size() for p in net.parameters()),torch.cuda.mem_get_info(j),flush=True)
            assert len(self.net.blocks)==len(net1.blocks)==28
            # Enter backend context once, outside workers. No thread races on global SDPA flags.
            def velocity_fn(noise: torch.Tensor, noise_x: torch.Tensor, timestep: torch.Tensor) -> torch.Tensor:
                start=time.perf_counter()
                def branch(item):
                    net,cond=item
                    with torch.inference_mode(),torch.cuda.device(0):
                        return self.denoise(noise,noise_x,timestep,cond,seoul_branch_net=net)
                with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
                    with ThreadPoolExecutor(max_workers=2) as pool:
                        cond_v,uncond_v=pool.map(branch,((self.net,condition),(net1,uncondition)))
                torch.cuda.synchronize(0);torch.cuda.synchronize(1)
                assert cond_v.device==uncond_v.device==noise_x.device
                assert torch.isfinite(cond_v).all() and torch.isfinite(uncond_v).all()
                velocity_pred = uncond_v + guidance * (cond_v - uncond_v)
                print("SEOUL_DUAL_CFG_PAIRED_SECONDS",time.perf_counter()-start,flush=True)
                return velocity_pred'''
    s=replace(s,before,after);ast.parse(s);p.write_text(s)
    p=root/DIT;s=p.read_text()
    s=replace(s,'''        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
            assert not torch.backends.cuda.math_sdp_enabled()
            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
            )''','''        assert not torch.backends.cuda.math_sdp_enabled()
        assert torch.backends.cuda.mem_efficient_sdp_enabled()
        result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
            q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
        )''')
    ast.parse(s);p.write_text(s)
    print('SEOUL_DUAL_CFG_PATCH_STATIC_OK; one real paired scheduler step, no video')
if __name__=='__main__':
    import sys
    patch(sys.argv[1])
