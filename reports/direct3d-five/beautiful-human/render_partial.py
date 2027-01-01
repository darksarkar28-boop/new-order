import bpy,sys
from mathutils import Vector
from pathlib import Path
p=Path(sys.argv[sys.argv.index('--')+1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(p/'minotaur_512_2m.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert meshes
vs=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(v[i] for v in vs) for i in range(3)));hi=Vector(tuple(max(v[i] for v in vs) for i in range(3)));ctr=(lo+hi)*.5;sz=max(hi-lo)
m=bpy.data.materials.new('Neutral diagnostic clay, not native texture');m.diffuse_color=(.62,.62,.62,1);m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.62,.62,.62,1)
for o in meshes:
 o.data.materials.clear();o.data.materials.append(m)
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=12;scene.cycles.use_denoising=False;scene.render.resolution_x=540;scene.render.resolution_y=540;scene.render.resolution_percentage=100
scene.world=bpy.data.worlds.new('Neutral world');scene.world.use_nodes=True;scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(.18,.18,.18,1)
for direction,energy in [((-1,-2,2),180),((1.5,-1,1),95),((.5,1.5,1.5),110)]:
 bpy.ops.object.light_add(type='AREA',location=ctr+Vector(direction)*sz);o=bpy.context.object;o.data.energy=energy*sz**2;o.data.size=sz;o.rotation_euler=(ctr-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=sz*1.12
for name,vec in [('front',(0,-1,.02)),('threequarter',(.7,-1,.08)),('back',(0,1,.02))]:
 cam.location=ctr+Vector(vec)*sz*2.5;cam.rotation_euler=(ctr-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(p/(name+'_geometry.png'));bpy.ops.render.render(write_still=True)
print('GEOMETRY ONLY',sum(len(o.data.polygons) for o in meshes))
