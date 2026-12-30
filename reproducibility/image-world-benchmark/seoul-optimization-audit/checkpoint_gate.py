"""Read-only Seoul vs stock vidax checkpoint coverage check.
Run with actual pinned model.pt on a trusted environment. Does not load a
runtime model, generate a video, change weights, or drop learned keys.
"""
import argparse, hashlib, json, re
from pathlib import Path
CHECKPOINT_SHA='35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f'
EXPECTED_EXT={
 'net.x_embedder.proj.1.weight': (2048,136),
 'net.ref_embedder.proj.1.weight': (2048,68),
 'net.la_embedder.proj.1.weight': (2048,68),
 'net.mask_embedder.proj.1.weight': (2048,4),
}
EXTRA_META={f'net.blocks.{i}.{a}.{n}._extra_state' for i in range(28)
            for a in ('self_attn','cross_attn') for n in ('q_norm','k_norm')} | {'net.t_embedding_norm._extra_state'}
BASE_TOP={'net.t_embedder.1.linear_1.weight','net.t_embedder.1.linear_2.weight',
          'net.t_embedding_norm.weight','net.crossattn_proj.0.weight','net.crossattn_proj.0.bias',
          'net.final_layer.linear.weight','net.final_layer.adaln_modulation.1.weight',
          'net.final_layer.adaln_modulation.2.weight'}
BLOCK_RE=re.compile(r'net\.blocks\.(?:[0-9]|1[0-9]|2[0-7])\.(?:adaln_modulation_(?:self_attn|cross_attn|mlp)\.[12]|(?:self_attn|cross_attn)\.(?:q_proj|k_proj|v_proj|output_proj|q_norm|k_norm)|mlp\.layer[12])\.weight$')
def classify(key, shape):
    if key in EXTRA_META: return 'metadata_pending_value_verification'
    if key in EXPECTED_EXT:
        return ('seoul_extension' if tuple(shape)==EXPECTED_EXT[key] else 'unexpected_extension_shape')
    if key.startswith('net.camera_net.'): return 'seoul_camera_extension'
    if key in BASE_TOP or BLOCK_RE.fullmatch(key): return 'stock_mapper_candidate'
    if key.startswith(('net.pos_embedder.','net.accum_')): return 'requires_buffer_or_learned_verification'
    return 'unrecognized'
def inspect_checkpoint(path):
    import torch
    path=Path(path); h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(8<<20),b''): h.update(block)
    assert h.hexdigest()==CHECKPOINT_SHA,'Checkpoint SHA mismatch'
    obj=torch.load(path,weights_only=True,map_location='cpu',mmap=True)
    assert isinstance(obj,dict),'Expected flat official state dict'
    entries=[]; groups={}
    for key,t in obj.items():
        assert isinstance(key,str) and isinstance(t,torch.Tensor),key
        group=classify(key,t.shape)
        if group=='metadata_pending_value_verification':
            assert t.dtype==torch.uint8 and t.numel()==5
            assert bytes(t.flatten().tolist()).hex()=='80047d942e'
            group='verified_empty_te_metadata'
        row=dict(key=key,shape=list(t.shape),dtype=str(t.dtype),numel=t.numel(),kind=group)
        entries.append(row)
        v=groups.setdefault(group,dict(tensors=0,elements=0))
        v['tensors']+=1;v['elements']+=t.numel()
    assert groups.get('verified_empty_te_metadata',{}).get('tensors')==113
    # Strict historical model state was 592 entries plus these 113 metadata items.
    assert len(entries)==705,len(entries)
    assert all(tuple(obj[k].shape)==sh for k,sh in EXPECTED_EXT.items())
    assert groups.get('seoul_camera_extension',{}).get('tensors',0)>0
    return dict(sha256=h.hexdigest(),total_checkpoint_entries=len(entries),
        group_counts=groups,entries=entries,stock_vidax_drop_in_compatible=False,
        caveat='Stock-key candidates still need actual Flax leaf shape/value matching. No tensor copied or inference done.')
def selftest():
    assert classify('net.x_embedder.proj.1.weight',(2048,136))=='seoul_extension'
    assert classify('net.x_embedder.proj.1.weight',(2048,72))=='unexpected_extension_shape'
    assert classify('net.la_embedder.proj.1.weight',(2048,68))=='seoul_extension'
    assert classify('net.camera_net.scale',(1,))=='seoul_camera_extension'
    assert classify('net.blocks.27.self_attn.q_proj.weight',(2048,2048))=='stock_mapper_candidate'
    assert classify('net.blocks.28.self_attn.q_proj.weight',(2048,2048))=='unrecognized'
    assert classify('net.blocks.0.self_attn.q_norm._extra_state',(5,))=='metadata_pending_value_verification'
    assert classify('net.bad.weight',(3,))=='unrecognized'
    assert 26%4!=0 and 26%2==0 and 16%(2*2)==0
    return {'synthetic_classifier_tests':9,'actual_checkpoint_test':'not run'}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--checkpoint');p.add_argument('--output');p.add_argument('--selftest',action='store_true');a=p.parse_args()
    assert bool(a.checkpoint)!=bool(a.selftest)
    result=selftest() if a.selftest else inspect_checkpoint(a.checkpoint)
    text=json.dumps(result,indent=2)
    if a.output: Path(a.output).write_text(text+'\n')
    print(text if a.selftest else json.dumps({k:v for k,v in result.items() if k!='entries'},indent=2))
