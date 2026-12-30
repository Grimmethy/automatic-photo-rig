"""Blender draws the bent-arm rig: the view goes round the front, the tray turns, the arm swings and slides. Plain shading on the processor.
blender -b --factory-startup -P blend_show.py -- DATA.npz OUTDIR PART PARTS [FRAMES] [THREADS]. Finished frames are skipped."""
import bpy,sys,math,os,time; import numpy as np; from mathutils import Matrix,Vector
data,out,part,parts=sys.argv[sys.argv.index('--')+1:][:4]; rest=sys.argv[sys.argv.index('--')+5:]; part,parts=int(part),int(parts); N=int(rest[0]) if rest else 150; t0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; D=np.load(data); PZ,S=map(float,D['size'])
mat=bpy.data.materials.new('paint'); mat.use_nodes=True; n=mat.node_tree; n.nodes.clear(); a=n.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; b=n.nodes.new('ShaderNodeBsdfDiffuse'); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(a.outputs[0],b.inputs[0]); n.links.new(b.outputs[0],o.inputs[0])
ob={}
for g in [k for k in D.files if k!='size' and k[-2:] not in('_c','_i')]:
    q=D[g]; me=bpy.data.meshes.new(g); me.vertices.add(3*len(q)); me.vertices.foreach_set('co',q.reshape(-1)); me.loops.add(3*len(q)); me.loops.foreach_set('vertex_index',np.arange(3*len(q),dtype='i4')); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,3*len(q),3,dtype='i4')); me.update(calc_edges=True)
    c=np.repeat(np.c_[D[g+'_c'],np.ones(len(q))],3,0).astype('f4'); me.color_attributes.new('Col','BYTE_COLOR','CORNER').data.foreach_set('color_srgb',c.reshape(-1)); me.materials.append(mat); ob[g]=bpy.data.objects.new(g,me); s.collection.objects.link(ob[g])
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
L=bpy.data.lights.new('sun','SUN'); L.energy=2.2; L.angle=.3; sun=bpy.data.objects.new('sun',L); s.collection.objects.link(sun)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera=cam; cam.data.sensor_width=36; cam.data.clip_end=500
r=s.render; r.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=8; s.cycles.max_bounces=2; s.cycles.use_denoising=True; r.use_persistent_data=True; r.film_transparent=True; r.threads_mode='FIXED'; r.threads=int(rest[1]) if len(rest)>1 else 2; s.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'
def aim(eye,look,half,W,H,path):
    cam.matrix_world=Matrix.Translation(eye)@(look-eye).to_track_quat('-Z','Y').to_matrix().to_4x4(); cam.data.lens=18/math.tan(math.radians(half)); r.resolution_x,r.resolution_y=W,H; r.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
print('READY %.1f s'%(time.time()-t0),flush=True)
for n in range(part,N,parts):
    f=n/(N-1); p,q=f'{out}/f{n:03d}.png',f'{out}/e{n:03d}.png'
    if os.path.exists(p) and os.path.exists(q): continue
    a=math.radians(77+206*f); el=math.radians(24); e=math.radians(5+40*(.5-.5*math.cos(4*math.pi*f))); d=S-5*(.5-.5*math.cos(2*math.pi*f)); piv=Matrix.Translation((0,0,PZ)); R=piv @ Matrix.Rotation(e,4,'Y') @ piv.inverted()
    ob['bend'].matrix_world=R; ob['reach'].matrix_world=R @ Matrix.Translation((S-d,0,0)); ob['unit'].matrix_world=Matrix.Rotation(math.radians(540*f),4,'Z')
    look=Vector((-4,0,8.5)); out3=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))); sun.rotation_euler=(out3+Vector((0,0,.8))).to_track_quat('Z','Y').to_euler()
    x=aim(look+75*out3,look,27,1280,720,p); y=aim(Vector((-(d-.05)*math.cos(e),0,PZ+(d-.05)*math.sin(e))),Vector((0,0,PZ)),20.6,500,482,q); print(f'FRAME {n} rig {x:.1f} s, camera {y:.1f} s, arm {d:.1f} in, {math.degrees(e):.0f} deg',flush=True)
