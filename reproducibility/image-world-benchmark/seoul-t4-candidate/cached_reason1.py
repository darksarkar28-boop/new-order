"""Use exact staged native Reason1 full-layer embeddings, not substitutes."""
import hashlib
import torch
from cosmos_predict2._src.imaginaire.utils.embedding_concat_strategy import EmbeddingConcatStrategy
class CachedReason1:
    def __init__(self,path,config):
        if config.embedding_concat_strategy != str(EmbeddingConcatStrategy.FULL_CONCAT):
            raise ValueError("cached embedding strategy mismatch")
        payload=torch.load(path,weights_only=True,map_location="cpu")
        assert payload["repo"]=="nvidia/Cosmos-Reason1-7B"
        assert payload["revision"]=="3210bec0495fdc7a8d3dbb8d58da5711eab4b423"
        assert payload["precision"]=="fp16"
        self.embeddings=payload["embeddings"]
        assert self.embeddings
        for text,tensor in self.embeddings.items():
            assert isinstance(text,str) and tensor.shape==(1,512,100352)
            assert tensor.dtype==torch.float16 and tensor.isfinite().all().item()
    def compute_text_embeddings_online(self,data_batch,input_caption_key):
        prompts=data_batch[input_caption_key]
        if isinstance(prompts,str): prompts=[prompts]
        result=[]
        for p in prompts:
            if p not in self.embeddings:
                raise KeyError("exact Reason1 prompt missing from native cache")
            print("REASON1_EXACT_CACHE_HIT",hashlib.sha256(p.encode()).hexdigest(),flush=True)
            result.append(self.embeddings[p])
        return torch.cat(result,dim=0).cuda()
