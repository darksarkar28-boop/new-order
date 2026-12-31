"""Render actual generated GLB geometry (no substitute or image generation)."""
import bpy, sys, math
from mathutils import Vector
from pathlib import Path
a=sys.argv[sys.argv.index('--')+1:];src=Path(a[0]);out=Path(a[1]);out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(src))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert meshes
coords=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(v[i] for v in coords) for i in range(3)));hi=Vector(tuple(max(v[i] for v in coords) for i in range(3)));ctr=(lo+hi)*.5;sz=max(hi-lo)
assert sz>0
mat=bpy.data.materials.new('Neutral sculpture');mat.diffuse_color=(0.64,0.66,0.68,1);mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(0.57,0.59,0.62,1);p.inputs['Roughness'].default_value=0.68
for o in meshes:
 o.data.materials.clear();o.data.materials.append(mat)
# Cycles CPU avoids unavailable EGL workbench initialization on the cloud host.
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=24;scene.cycles.use_denoising=False
scene.render.resolution_x=720;scene.render.resolution_y=720;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False
scene.world=bpy.data.worlds.new('Neutral world');scene.world.use_nodes=True;scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(0.18,0.18,0.18,1);scene.world.node_tree.nodes.get('Background').inputs[1].default_value=0.65
def light(name,direction,energy,size):
 bpy.ops.object.light_add(type='AREA',location=ctr+Vector(direction)*sz);o=bpy.context.object;o.name=name;o.data.energy=energy*sz**2;o.data.shape='DISK';o.data.size=size*sz;o.rotation_euler=((ctr-o.location).to_track_quat('-Z','Y')).to_euler()
light('Key',(-1.2,-2,1.8),180,1.1);light('Fill',(1.4,-1,0.8),90,1.1);light('Rim',(0.4,1.5,1.5),140,1.0)
bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO'
def render(name,vec,target,scale):
 cam.location=target+Vector(vec)*sz*2.5;cam.rotation_euler=((target-cam.location).to_track_quat('-Z','Y')).to_euler();cam.data.ortho_scale=scale;scene.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
render('front',(0,-1,0.06),ctr,sz*1.12);render('threequarter',(0.72,-1,0.18),ctr,sz*1.16);render('back',(0,1,0.06),ctr,sz*1.12)
# Local head/armor crop from generated geometry, not AI imagery.
target=ctr+Vector((0,0,sz*.27));render('upper_detail',(0,-1,0.05),target,sz*.49)
print('BLENDER_NATIVE',src,'meshes',len(meshes),'bounds',tuple(lo),tuple(hi),'vertices',sum(len(o.data.vertices) for o in meshes),'triangles',sum(len(o.data.polygons) for o in meshes),flush=True)
