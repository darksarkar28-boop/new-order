"""Import the exact FlashWorld F11 SPZ and save a native Blender 5.3 scene.
Usage: blender -b --factory-startup --python rebuild_f11.py -- /path/gaussians.spz /path/F11.blend
"""
import bpy,sys,pathlib,hashlib,math
assert bpy.app.version >= (5,3,0), "Requires native SPZ support in Blender 5.3+"
spz,out=map(lambda x:pathlib.Path(x).resolve(),sys.argv[sys.argv.index('--')+1:][:2])
assert hashlib.sha256(spz.read_bytes()).hexdigest()=='a620d3f8c357aab11db1afaecacf1aaa4c2bccef2fd2f03be0c979f6672571cf'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
assert bpy.ops.wm.spz_import(filepath=str(spz))=={'FINISHED'}
obj=next(x for x in bpy.context.scene.objects if x.type=='POINTCLOUD')
assert obj.data.type=='GAUSSIAN_SPLAT' and len(obj.data.points)==4055040
assert all(name in obj.data.attributes for name in ['position','scale','rotation','radiance:base']+['radiance:sh_'+str(i) for i in range(8)])
obj.name='FlashWorld F11 • native 4,055,040 Gaussians'
obj['source_spz_sha256']='a620d3f8c357aab11db1afaecacf1aaa4c2bccef2fd2f03be0c979f6672571cf'
scene=bpy.context.scene
camdat=bpy.data.cameras.new('FlashWorld source camera');cam=bpy.data.objects.new('FlashWorld source camera',camdat);scene.collection.objects.link(cam)
cam.location=(0,0,0);cam.rotation_euler=(math.pi/2,0,0);camdat.lens=36*427.5/704;camdat.sensor_width=36;camdat.sensor_fit='HORIZONTAL';camdat.clip_start=.01;camdat.clip_end=80;scene.camera=cam
scene.render.resolution_x=704;scene.render.resolution_y=480;scene.render.resolution_percentage=100;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.view_settings.view_transform='Standard';scene.world.color=(.05,.05,.05)
for o in bpy.context.selected_objects:o.select_set(False)
obj.select_set(True);bpy.context.view_layer.objects.active=obj
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.type='SOLID';space.clip_end=80
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=24;scene.cycles.use_denoising=True
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
print('SPZ native verified',obj.data.type,len(obj.data.points),str(out),flush=True)
