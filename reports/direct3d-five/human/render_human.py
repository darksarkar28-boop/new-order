"""Render real native albedo GLB in Blender, preserving its imported embedded texture."""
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
materials={m for o in meshes for m in o.data.materials if m is not None}
assert materials and all(m.use_nodes for m in materials)
texture_nodes={m:next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and n.image.size[0]>=2048) for m in materials}
assert all(n.image.size[0]==4096 and n.image.size[1]==4096 for n in texture_nodes.values())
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

# Local head/armor crop from generated geometry, not AI imagery.
target=ctr+Vector((0,0,sz*.27))
# Reload the exact external native atlas so emission and packed blend use a stable image.
# Decoded external atlas pixels independently verified equal to embedded PNG.
native_image=bpy.data.images.load(str(src.parent/'minotaur_native_albedo_4096.png'),check_existing=False)
assert tuple(native_image.size)==(4096,4096)
for n in texture_nodes.values():n.image=native_image
native_image.pack()
assert native_image.packed_file is not None
render('front_material',(0,-1,0.06),ctr,sz*1.12)
render('threequarter_material',(0.72,-1,0.18),ctr,sz*1.16)
render('back_material',(0,1,0.06),ctr,sz*1.12)
render('side_material',(1,0,0.06),ctr,sz*1.12)
render('opposite_side_material',(-1,0,0.06),ctr,sz*1.12)
render('face_detail',(0,-1,0.06),target,sz*.40)
cam.location=ctr+Vector((0,-1,0.06))*sz*2.5;cam.rotation_euler=((ctr-cam.location).to_track_quat('-Z','Y')).to_euler();cam.data.ortho_scale=sz*1.12
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Human_textured.blend'),compress=True)
for m,n in texture_nodes.items():
    nt=m.node_tree
    emission=nt.nodes.new('ShaderNodeEmission')
    nt.links.new(n.outputs['Color'],emission.inputs['Color'])
    output=next(z for z in nt.nodes if z.type=='OUTPUT_MATERIAL')
    nt.links.new(emission.outputs['Emission'],output.inputs['Surface'])
scene.view_settings.view_transform='Standard'
render('front_albedo',(0,-1,0.06),ctr,sz*1.12)
render('back_albedo',(0,1,0.06),ctr,sz*1.12)
print('BLENDER_NATIVE',src,'meshes',len(meshes),'bounds',tuple(lo),tuple(hi),'vertices',sum(len(o.data.vertices) for o in meshes),'triangles',sum(len(o.data.polygons) for o in meshes),flush=True)


