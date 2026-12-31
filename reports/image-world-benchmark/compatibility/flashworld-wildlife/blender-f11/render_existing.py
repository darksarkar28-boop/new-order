import bpy, sys, pathlib, time, math
from mathutils import Vector
p=pathlib.Path.cwd()
s=bpy.context.scene
mode=sys.argv[sys.argv.index('--')+1]
s.render.resolution_x=704;s.render.resolution_y=480;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.threads_mode='FIXED';s.render.threads=3
s.view_settings.view_transform='Standard'
if mode=='CYCLES':
 s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=4;s.cycles.use_denoising=False
elif mode.startswith('WORKBENCH'):
 s.render.engine='BLENDER_WORKBENCH';sh=s.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=False;sh.show_cavity=False;sh.show_object_outline=False;sh.background_type='WORLD'
elif mode.startswith('EEVEE'):
 s.render.engine='BLENDER_EEVEE'
else: raise ValueError(mode)
s.render.filepath=str(p/(mode.lower()+'_native.png'))
print('RENDER_START',mode,flush=True);t=time.monotonic();bpy.ops.render.render(write_still=True)
print('RENDER_DONE',mode,time.monotonic()-t,flush=True)
