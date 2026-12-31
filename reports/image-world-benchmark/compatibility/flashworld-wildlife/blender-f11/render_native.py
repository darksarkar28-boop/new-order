import bpy, pathlib, math, sys, json, time
from mathutils import Matrix, Vector, Quaternion
p=pathlib.Path.cwd()
scene=bpy.context.scene
obj=next(o for o in scene.objects if o.type=='POINTCLOUD')
assert obj.data.type=='GAUSSIAN_SPLAT' and len(obj.data.points)==4055040
obj.name='FlashWorld F11 • native 4,055,040 Gaussians'
obj['source_spz_sha256']='a620d3f8c357aab11db1afaecacf1aaa4c2bccef2fd2f03be0c979f6672571cf'
camdat=bpy.data.cameras.new('FlashWorld source camera');cam=bpy.data.objects.new('FlashWorld source camera',camdat);scene.collection.objects.link(cam)
cam.location=(0,0,0);cam.rotation_euler=(math.pi/2,0,0)
camdat.lens=36*427.5/704;camdat.sensor_width=36;camdat.sensor_fit='HORIZONTAL';camdat.clip_start=.01;camdat.clip_end=80
scene.camera=cam
scene.render.resolution_x=704;scene.render.resolution_y=480;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
scene.view_settings.view_transform='Standard'
scene.render.film_transparent=False
scene.world.color=(0.05,0.05,0.05)
for o in bpy.context.selected_objects:o.select_set(False)
obj.select_set(True);bpy.context.view_layer.objects.active=obj
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.type='SOLID';space.clip_end=80
# preserve camera-fitted editable scene before actual render
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/'F11_native_Blender53.blend'),compress=True)
mode=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'WORKBENCH'
if mode=='WORKBENCH':
    scene.render.engine='BLENDER_WORKBENCH'
    s=scene.display.shading;s.light='STUDIO';s.color_type='MATERIAL';s.show_shadows=False;s.show_cavity=False;s.show_object_outline=False;s.background_type='WORLD'
    # Workbench's native splats are shown as geometry/solid
elif mode=='EEVEE':
    scene.render.engine='BLENDER_EEVEE'
elif mode=='CYCLES':
    scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=8;scene.cycles.use_denoising=False;scene.render.threads_mode='FIXED';scene.render.threads=3
else: raise ValueError(mode)
out=p/(mode.lower()+'_native.png')
scene.render.filepath=str(out)
print('RENDER_START',mode,flush=True);t=time.monotonic()
bpy.ops.render.render(write_still=True)
print('RENDER_DONE',mode,str(out),time.monotonic()-t,flush=True)
