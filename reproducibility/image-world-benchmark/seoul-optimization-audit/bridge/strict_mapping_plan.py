"""Classify every actual Seoul state key; fail closed on any loss or mismatch.

The stock Flax names/dimensions are from pinned vidax CosmosDiT. These are
target-layout assertions, not proof an instantiated Flax model runs them.
The extension destinations belong to the proposed extension bridge.
"""
import json, argparse
from pathlib import Path
from extension_bridge import extension_shape_ledger, EXTENSION
D=2048; F=8192; HEAD=128; CONTEXT=1024; RAW=100352; LORA=256; BLOCKS=28
STOCK={}
def add(k,p,s):STOCK['net.'+k]=(p,tuple(s))
add('t_embedder.1.linear_1.weight','t_embedder_1_linear_1/kernel',(D,D))
add('t_embedder.1.linear_2.weight','t_embedder_1_linear_2/kernel',(3*D,D))
add('t_embedding_norm.weight','t_embedding_norm/scale',(D,))
add('crossattn_proj.0.weight','crossattn_proj_0/kernel',(CONTEXT,RAW))
add('crossattn_proj.0.bias','crossattn_proj_0/bias',(CONTEXT,))
add('final_layer.linear.weight','final_layer/linear/kernel',(64,D))
add('final_layer.adaln_modulation.1.weight','final_layer/adaln_modulation_1/kernel',(LORA,D))
add('final_layer.adaln_modulation.2.weight','final_layer/adaln_modulation_2/kernel',(2*D,LORA))
for i in range(BLOCKS):
    b=f'blocks.{i}.';t=f'blocks_{i}/'
    for attn in ('self_attn','cross_attn'):
        for n in ('q_proj','k_proj','v_proj','output_proj','q_norm','k_norm'):
            leaf='scale' if n.endswith('norm') else 'kernel'
            shape=(HEAD,) if leaf=='scale' else (D,CONTEXT if attn=='cross_attn' and n in ('k_proj','v_proj') else D)
            add(b+attn+'.'+n+'.weight',t+attn+'_'+n+'/'+leaf,shape)
    add(b+'mlp.layer1.weight',t+'mlp_layer1/kernel',(F,D))
    add(b+'mlp.layer2.weight',t+'mlp_layer2/kernel',(D,F))
    for kind in ('self_attn','cross_attn','mlp'):
        add(b+'adaln_modulation_'+kind+'.1.weight',t+'adaln_modulation_'+kind+'_1/kernel',(LORA,D))
        add(b+'adaln_modulation_'+kind+'.2.weight',t+'adaln_modulation_'+kind+'_2/kernel',(3*D,LORA))
META={f'net.blocks.{i}.{a}.{n}._extra_state' for i in range(28) for a in ('self_attn','cross_attn') for n in ('q_norm','k_norm')}|{'net.t_embedding_norm._extra_state'}
BUFFERS={'net.pos_embedder.seq':(128,), 'net.pos_embedder.dim_spatial_range':(21,), 'net.pos_embedder.dim_temporal_range':(22,)}
COUNTERS={'net.accum_video_sample_counter','net.accum_image_sample_counter','net.accum_iteration','net.accum_train_in_hours'}
def flax_shape(s):
    if len(s)==1:return list(s)
    if len(s)==2:return list(s[::-1])
    if len(s)==4:return [s[2],s[3],s[1],s[0]]
    if len(s)==5:return [s[2],s[3],s[4],s[1],s[0]]
    raise ValueError(f'unsupported rank {s}')
def plan(ledger):
    assert ledger['sha256']=='35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f'
    entries=ledger['entries']; extension_shape_ledger(entries)
    seen={r['key']:r for r in entries}; expected=set(STOCK)|set(EXTENSION)|META|set(BUFFERS)|COUNTERS
    assert len(entries)==len(seen)==705 and len(STOCK)==568
    if set(seen)!=expected:raise ValueError({'missing':sorted(expected-set(seen)),'unknown':sorted(set(seen)-expected)})
    output=[]; paths=set()
    for k in sorted(seen):
        row=seen[k];shape=tuple(row['shape'])
        if k in STOCK or k in EXTENSION:
            if k in STOCK:
                path,expect=STOCK[k];assert shape==expect,(k,shape,expect);kind='stock_named_shape_match'
            else:path='/'.join(EXTENSION[k]);kind='extension_named_shape_match'
            assert row['dtype']=='torch.bfloat16' and path not in paths,k;paths.add(path)
            output.append(dict(key=k,kind=kind,dtype=row['dtype'],source_shape=list(shape),target_path='params/'+path,target_shape=flax_shape(shape),numel=row['numel']))
        elif k in META:
            assert row['kind']=='verified_empty_te_metadata' and shape==(5,) and row['dtype']=='torch.uint8'; output.append(dict(key=k,kind='verified_empty_metadata',source_shape=list(shape),dtype=row['dtype']))
        elif k in BUFFERS:
            assert shape==BUFFERS[k] and row['dtype']=='torch.bfloat16';output.append(dict(key=k,kind='preserve_exact_rope_buffer',source_shape=list(shape),dtype=row['dtype'],target_path='source_buffers/'+k))
        else:
            assert k in COUNTERS and shape==();output.append(dict(key=k,kind='preserve_scalar_bookkeeping',dtype=row['dtype'],source_shape=[],target_path='source_buffers/'+k))
    assert len(paths)==585
    return dict(checkpoint_sha256=ledger['sha256'],total_accounted_keys=len(output),learned_target_leaves=len(paths),learned_elements=sum(x.get('numel',0) for x in output),unmapped_keys=0,
      caveat='Static destination names/shapes only; actual Flax tree instantiation, dtype/operation parity, TPU sharding and complete step were not verified.',entries=output)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('ledger',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    r=plan(json.loads(a.ledger.read_text()));a.output.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='entries'},indent=2))
