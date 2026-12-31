import bpy,numpy as np,pathlib,time
from mathutils import Vector
p=pathlib.Path.cwd();s=bpy.context.scene;obj=next(o for o in s.objects if o.type=='POINTCLOUD')
d=obj.data;n=len(d.points)
a=np.empty((n,4),np.float32);d.attributes['radiance:base'].data.foreach_get('vector',a.ravel())
alpha=a[:,3];pos=np.empty((n,3),np.float32);d.attributes['position'].data.foreach_get('vector',pos.ravel())
keep=alpha>=0.08;print('OPACITY_FILTER',n,int(keep.sum()),flush=True)
# Native coordinates, subset selected using original opacity (no reconstructed surface).
xyz=pos[keep];mesh=bpy.data.meshes.new('Opacity filtered splat centers');mesh.vertices.add(len(xyz));mesh.vertices.foreach_set('co',xyz.ravel());mesh.update()
mobj=bpy.data.objects.new('Opacity-filtered native coordinates',mesh);s.collection.objects.link(mobj);obj.hide_render=True
# Create simple depth-color point geometry using native center distance along forward axis.
attr=mesh.attributes.new('displaydepth','FLOAT','POINT');attr.data.foreach_set('value',np.clip((xyz[:,1]-0.7)/7,0,1).astype(np.float32))
mat=bpy.data.materials.new('Depth diagnostic');mat.use_nodes=True;nds=mat.node_tree.nodes;nds.clear();links=mat.node_tree.links
out=nds.new('ShaderNodeOutputMaterial');em=nds.new('ShaderNodeEmission');ramp=nds.new('ShaderNodeValToRGB');att=nds.new('ShaderNodeAttribute');att.attribute_name='displaydepth'
ramp.color_ramp.elements[0].color=(1.0,.45,.12,1);ramp.color_ramp.elements[1].color=(.05,.35,1.,1);links.new(att.outputs['Fac'],ramp.inputs['Fac']);links.new(ramp.outputs['Color'],em.inputs['Color']);links.new(em.outputs[0],out.inputs['Surface'])
g=bpy.data.node_groups.new('Point centers','GeometryNodeTree');g.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
gi=g.nodes.new('NodeGroupInput');go=g.nodes.new('NodeGroupOutput');points=g.nodes.new('GeometryNodeMeshToPoints');points.mode='VERTICES';points.inputs['Radius'].default_value=.0025;matn=g.nodes.new('GeometryNodeSetMaterial');matn.inputs['Material'].default_value=mat
g.links.new(gi.outputs['Geometry'],points.inputs['Mesh']);g.links.new(points.outputs['Points'],matn.inputs['Geometry']);g.links.new(matn.outputs['Geometry'],go.inputs['Geometry']);mod=mobj.modifiers.new('Point diagnostic','NODES');mod.node_group=g
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=8;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=3
s.world.color=(.01,.01,.01)
s.render.filepath=str(p/'F11_blender_opacity_filtered_depth_points.png')
t=time.monotonic();bpy.ops.render.render(write_still=True);print('SUCCESS_POINTS',time.monotonic()-t,flush=True)
