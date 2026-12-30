import unittest
import numpy as np
from extension_bridge import *
class TestBridge(unittest.TestCase):
    def test_patchify_order(self):
        x=np.arange(2*3*4*6).reshape(1,2,3,4,6)
        y=patchify(x)
        np.testing.assert_array_equal(y[0,1,1,2],x[0,:,1,2:4,4:6].reshape(-1))
    def test_main_condition_and_order(self):
        lat=np.arange(64,dtype=np.float32).reshape(1,16,1,2,2)
        w=np.full_like(lat,8); mask=np.zeros((1,1,1,2,2),np.float32)
        cond=mask.copy(); cond[...,0,0]=1; warp_mask=np.ones_like(mask); pad=2*np.ones_like(mask)
        weights={"net.x_embedder.proj.1.weight":np.eye(136,dtype=np.float32),
            "net.mask_embedder.proj.1.weight":np.pad(np.eye(4,dtype=np.float32),((0,132),(0,0)))}
        y=embed_main(lat,cond,w,warp_mask,pad,weights)[0,0,0,0]
        expected=np.concatenate([lat,cond,w*(1-cond),pad],axis=1).reshape(-1); expected[:4]+=(warp_mask*(1-cond)).reshape(-1)
        np.testing.assert_array_equal(y,expected)
    def test_aux(self):
        x=np.arange(2*16*4,dtype=np.float32).reshape(1,2,16,1,2,2)
        y=embed_aux(x,np.eye(68,dtype=np.float32))
        self.assertEqual(y.shape,(1,2,1,1,68))
        np.testing.assert_array_equal(y[0,1,0,0,:64],x[0,1].ravel()); self.assertTrue((y[...,64:]==0).all())
    def test_unshuffle_temporal(self):
        x=np.arange(2*4*4).reshape(1,2,4,4)
        y=pixel_unshuffle(x,2)
        np.testing.assert_array_equal(y[0,:,1,0],x[0,:,2:4,0:2].ravel())
        p,t=temporal_mean(np.arange(5,dtype=np.float32).reshape(5,1,1,1),1,5)
        self.assertEqual(t,3); np.testing.assert_array_equal(p.ravel(),[.5,2.5,4.0])
    def test_camera_projection(self):
        # Independent explicit camera arithmetic using a tiny factor=1, actual
        # two GroupNorm groups and exact two temporal reductions.
        rng=np.random.default_rng(42)
        a=rng.standard_normal((1,5,6,4,4)).astype(np.float32)
        p="net.camera_net."; weights={}
        def add(name,shape):
            weights[p+name]=rng.standard_normal(shape).astype(np.float32)/10
        for stage,inc,out in (("encode_first",6,4),("encode_second",4,2)):
            add(stage+".0.weight",(out,inc,1,1));add(stage+".0.bias",(out,))
            add(stage+".1.weight",(out,));add(stage+".1.bias",(out,))
        add("final_proj.weight",(2,2,1,1));add("final_proj.bias",(2,)); add("camera_proj.weight",(3,2,1,2,2));add("camera_proj.bias",(3,));add("scale",(1,))
        actual=camera_encode(a,weights,factor=1)
        def conv(x,name):
            k,bias=weights[p+name+".weight"],weights[p+name+".bias"]
            return np.stack([np.sum(x*k[o,:,0,0][None,:,None,None],axis=1)+bias[o] for o in range(len(bias))],axis=1)
        def pool(x):
            return np.stack([x[i:i+2].mean(axis=0) for i in range(0,len(x),2)])
        x=a[0]
        for stage in ("encode_first","encode_second"):
            x=conv(x,stage+".0"); gamma=weights[p+stage+".1.weight"];beta=weights[p+stage+".1.bias"]
            for frame in range(len(x)):
                for group in np.array_split(np.arange(x.shape[1]),2):
                    z=x[frame,group];x[frame,group]=(z-z.mean())/np.sqrt(z.var()+1e-5)*gamma[group,None,None]+beta[group,None,None]
            x=pool(np.maximum(x,0))
        x=conv(x,"final_proj"); k=weights[p+"camera_proj.weight"];bias=weights[p+"camera_proj.bias"]
        expected=np.empty((1,len(x),2,2,3),dtype=np.float32)
        for t in range(len(x)):
            for i in range(2):
                for j in range(2):
                    for o in range(3):
                        expected[0,t,i,j,o]=(np.sum(x[t,:,2*i:2*i+2,2*j:2*j+2]*k[o,:,0])+bias[o])*weights[p+"scale"][0]
        np.testing.assert_allclose(actual,expected,rtol=1e-5,atol=2e-7)
    def test_rope_join(self):
        f=tuple(np.array([1.,.25],np.float32) for _ in range(3))
        main=np.zeros((2,20,2,3,4),np.float32);la=np.ones((2,1,2,3,4),np.float32);ref=np.full((2,5,2,3,4),2,np.float32)
        main_angles=np.zeros((120,1,1,12),np.float32)
        x,angles=join_tokens_and_angles(main,la,ref,main_angles,np.array([[20],[24]]),np.array([[1,2,3,4,5],[5,4,3,2,1]]),f)
        self.assertEqual(x.shape,(2,26,2,3,4));self.assertEqual(angles.shape,(2,156,1,1,12))
        self.assertEqual(angles[1,120,0,0,0],24);self.assertEqual(angles[0,126,0,0,0],55)
        np.testing.assert_array_equal(angles[...,0:6],angles[...,6:12])
    def test_timestep_and_output(self):
        np.testing.assert_array_equal(align_timestep_for_blocks(np.array([1,2]),26)[:,25],np.array([1,2]))
        with self.assertRaises(ValueError):align_timestep_for_blocks(np.zeros((1,20)),26)
        x=np.arange(1*3*1*1*8).reshape(1,3,1,1,8); y=unpatchify_main(x,2,channels=2)
        self.assertEqual(y.shape,(1,2,2,2,2));np.testing.assert_array_equal(y[0,:,0,0,1],x[0,0,0,0,2:4])
    def test_flax_layout(self):
        x=np.arange(2*3*1*2*2).reshape(2,3,1,2,2);y=flax_layout(x)
        self.assertEqual(y.shape,(1,2,2,3,2)); self.assertEqual(y[0,1,0,2,1],x[1,2,0,1,0])
if __name__=='__main__':unittest.main()
