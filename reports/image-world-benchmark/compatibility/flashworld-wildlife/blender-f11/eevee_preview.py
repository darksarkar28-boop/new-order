import bpy,time,pathlib
p=pathlib.Path.cwd();s=bpy.context.scene
o=next(x for x in s.objects if x.type=='POINTCLOUD');assert len(o.data.points)==4055040 and o.data.type=='GAUSSIAN_SPLAT'
s.render.engine='BLENDER_EEVEE';s.eevee.taa_render_samples=4
s.render.resolution_x=704;s.render.resolution_y=480;s.render.resolution_percentage=50
s.render.filepath=str(p/'F11_blender_eevee_preview.png');print('EEVEE_START',flush=True);t=time.monotonic();bpy.ops.render.render(write_still=True);print('EEVEE_DONE',time.monotonic()-t,flush=True)
