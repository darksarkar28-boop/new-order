"""One-chunk end-to-end extension of Attempt 8. No safety bypass."""
from pathlib import Path
import ast
def patch(root):
    p=Path(root)/"cosmos_predict2/_src/predict2/models/video2world_model_rectified_flow_warp_ref.py"
    s=p.read_text()
    stop='                if step_idx==0:\n                    raise RuntimeError("SEOUL_RESIDENT_PROBE_COMPLETE_NO_VIDEO")\n'
    assert s.count(stop)==1
    s=s.replace(stop,"")
    s=s.replace('if step_idx == 0 or (step_idx + 1) % 5 == 0:', 'if True:  # check and record every real step')
    marker='        return latents\n'
    assert s.count(marker)==1
    restore='''        # The local velocity closure owns the independently resident cuda:1
        # net. Release it before restoring the float32 Wan decoder on cuda:1.
        # Single chunk only; next chunk would require reinitializing conditioning.
        import gc
        assert torch.isfinite(latents).all().item()
        assert not self.net.is_context_parallel_enabled
        del velocity_fn
        self.net.to("cpu")
        gc.collect()
        for gpu in (0,1):
            with torch.cuda.device(gpu):
                torch.cuda.synchronize(gpu)
                torch.cuda.empty_cache()
        wan=self.tokenizer.model
        assert str(wan.device)=="cuda:1" and wan.dtype==torch.float32
        wan.model.to(device="cuda:1")
        assert all(p.device.type=="cuda" and p.device.index==1 for p in wan.model.parameters())
        print("SEOUL_ALL_DENOISE_STEPS_DONE_VAE_RESTORED",len(timesteps),torch.cuda.mem_get_info(1),flush=True)
        return latents
'''
    s=s.replace(marker,restore);ast.parse(s,filename=str(p));p.write_text(s)
    print("SEOUL_ONE_CHUNK_LIFECYCLE_PATCH_STATIC_OK",flush=True)
if __name__=='__main__':
    import sys
    patch(sys.argv[1])
