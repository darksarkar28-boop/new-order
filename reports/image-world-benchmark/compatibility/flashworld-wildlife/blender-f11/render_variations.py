import bpy, pathlib, math, json, time, numpy as np, sys
from mathutils import Matrix, Vector, Quaternion
p=pathlib.Path.cwd();scene=bpy.context.scene
obj=next(o for o in scene.objects if o.type=='POINTCLOUD')
assert len(obj.data.points)==4055040 and obj.data.type=='GAUSSIAN_SPLAT'
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=24;scene.cycles.use_denoising=True
scene.render.threads_mode='FIXED';scene.render.threads=3
scene.view_settings.view_transform='Standard';scene.render.resolution_x=704;scene.render.resolution_y=480;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
cam=scene.camera;cams=json.loads((p/'native_outputs/F11/result.json').read_text())['case']['cameras']
conv=Matrix.Rotation(math.pi/2,3,'X')
def pose(i):
 c=cams[i];cam.location=conv@Vector(c['position']);cam.rotation_mode='QUATERNION';cam.rotation_quaternion=(conv@Quaternion(c['quaternion']).to_matrix()).to_quaternion()
def render(name):
 out=p/(name+'.png');scene.render.filepath=str(out);t=time.monotonic();print('START',name,flush=True);bpy.ops.render.render(write_still=True);print('DONE',name,time.monotonic()-t,flush=True)
mode=sys.argv[sys.argv.index('--')+1]
if mode=='VIEWS':
 pose(0);render('F11_blender_native_color_front')
 pose(23);render('F11_blender_native_color_shifted')
 # third camera outside original trajectory, deliberate genuine novel-view test
 cam.location=(1.65,-0.75,1.25);cam.rotation_quaternion=(Vector((0.0,2.6,0.0))-cam.location).to_track_quat('-Z','Y');render('F11_blender_native_color_new_angle')
elif mode=='GEOMETRY':
 pose(0);scene.cycles.samples=12;scene.cycles.use_denoising=True
 data=obj.data
 print('POINTCLOUD_TYPE_OPTIONS',[(i.identifier,i.name) for i in data.bl_rna.properties['type'].enum_items],flush=True)
 # Blender native GSplat appearance-neutral diagnostic: retain scale, rotation, opacity; change only radiance coefficients temporarily.
 base=data.attributes['radiance:base'];print('BASE_PROPS',list(base.data[0].bl_rna.properties.keys()),flush=True)
 print('BASE_EXAMPLE',str(base.data[0]),flush=True)
 arr=np.empty((len(data.points),4),dtype=np.float32);base.data.foreach_get('vector',arr.ravel());print('BASE_RANGE',np.percentile(arr[::32],[0,50,100],axis=0),flush=True)
 # gray sRGB radiance (RGB channels); alpha retained exactly
 arr[:,:3]=0.7;base.data.foreach_set('vector',arr.ravel())
 for a in data.attributes:
  if a.name.startswith('radiance:sh_'):
   a.data.foreach_set('vector',np.zeros(len(data.points)*3,dtype=np.float32))
 render('F11_blender_neutral_radiance')
elif mode=='POINTS':
 pose(0);scene.cycles.samples=8;scene.cycles.use_denoising=False
 data=obj.data;data.type='POINTS'
 rad=data.attributes.get('radius') or data.attributes.new('radius','FLOAT','POINT')
 rad.data.foreach_set('value',np.full(len(data.points),0.0025,np.float32))
 mat=bpy.data.materials.new('Diagnostic points emission');mat.use_nodes=True
 nodes=mat.node_tree.nodes;nodes.clear();out=nodes.new('ShaderNodeOutputMaterial');em=nodes.new('ShaderNodeEmission');em.inputs['Color'].default_value=(0.7,0.85,1.0,1.0);em.inputs['Strength'].default_value=1.0;mat.node_tree.links.new(em.outputs[0],out.inputs['Surface'])
 data.materials.clear();data.materials.append(mat)
 render('F11_blender_point_geometry')
else:raise ValueError(mode)
