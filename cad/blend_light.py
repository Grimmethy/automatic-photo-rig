"""Lit stills: the ring light is the only strong light. Odd models are glossy, even ones matte. Brightness is not matched to the real light.
blender -b --factory-startup -P blend_light.py -- DATA.npz OUTDIR SAMPLES THREADS NAME... (c10 = camera view at 10 degrees, rig = the whole rig)"""
import bpy,sys,math,os,time; import numpy as np; from mathutils import Matrix,Vector
v=sys.argv[sys.argv.index('--')+1:]; data,out,samples,threads,names=v[0],v[1],int(v[2]),int(v[3]),v[4:]
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; D=np.load(data); PZ,S=map(float,D['size'])
def paint(name,rough,spec):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; a=n.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; n.links.new(a.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; return m
matte,gloss=paint('matte',.85,.3),paint('gloss',.22,.5); lamp=bpy.data.materials.new('ring'); lamp.use_nodes=True; n=lamp.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); e.inputs[0].default_value=(1,.97,.92,1); e.inputs[1].default_value=22
ob={}
for g in [k for k in D.files if k!='size' and k[-2:] not in('_c','_i')]:
    q=D[g]; c=D[g+'_c']; me=bpy.data.meshes.new(g); me.vertices.add(3*len(q)); me.vertices.foreach_set('co',q.reshape(-1)); me.loops.add(3*len(q)); me.loops.foreach_set('vertex_index',np.arange(3*len(q),dtype='i4')); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,3*len(q),3,dtype='i4')); me.update(calc_edges=True)
    me.color_attributes.new('Col','BYTE_COLOR','CORNER').data.foreach_set('color_srgb',np.repeat(np.c_[c,np.ones(len(q))],3,0).astype('f4').reshape(-1)); [me.materials.append(x) for x in(matte,gloss,lamp)]
    k=np.zeros(len(q),'i4')
    if g=='unit': k=(D['unit_i']%2).astype('i4')
    if g=='reach':                              # only the face of the ring towards the models shines
        w=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); w/=np.linalg.norm(w,axis=1)[:,None]+1e-12; ring=np.abs(c-np.array([255,246,208])/255).max(1)<.01; k[ring&(w[:,0]>.9)]=2; print('ring faces',ring.sum(),'shining',(k==2).sum(),flush=True)
    me.polygons.foreach_set('material_index',k); ob[g]=bpy.data.objects.new(g,me); s.collection.objects.link(ob[g])
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.06
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera=cam; cam.data.sensor_width=36; cam.data.clip_end=500
r=s.render; r.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples; s.cycles.use_denoising=True; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=threads; s.view_settings.view_transform='AgX'; r.image_settings.file_format='PNG'
def raw(name):                                  # RAW=1: also the plain light values, for comparing with light.py
    if not os.environ.get('RAW'): return
    im=bpy.data.images.load(f'{out}/{name}.exr'); a=np.empty(len(im.pixels),'f4'); im.pixels.foreach_get(a); np.save(f'{out}/{name}.npy',a.reshape(im.size[1],im.size[0],4)[::-1,:,:3])
if os.environ.get('RAW'): r.image_settings.file_format='OPEN_EXR'
for name in names:
    e=math.radians(int(name[1:]) if name!='rig' else 30); piv=Matrix.Translation((0,0,PZ)); R=piv @ Matrix.Rotation(e,4,'Y') @ piv.inverted(); ob['bend'].matrix_world=ob['reach'].matrix_world=R; ob['unit'].matrix_world=Matrix.Rotation(math.radians(20),4,'Z')
    if name=='rig': look=Vector((-4,0,8.5)); a,el=math.radians(230),math.radians(24); eye=look+75*Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))); half,W,H=22,1280,860
    else: look=Vector((0,0,PZ)); eye=Vector((-(S-.02)*math.cos(e),0,PZ+(S-.02)*math.sin(e))); half,W,H=20.6,1000,964
    cam.matrix_world=Matrix.Translation(eye)@(look-eye).to_track_quat('-Z','Y').to_matrix().to_4x4(); cam.data.lens=18/math.tan(math.radians(half)); r.resolution_x,r.resolution_y=W,H; r.filepath=f'{out}/{name}'+('.exr' if os.environ.get('RAW') else '.png'); t=time.time(); bpy.ops.render.render(write_still=True); raw(name); print(f'LIT {name} {time.time()-t:.1f} s',flush=True)
