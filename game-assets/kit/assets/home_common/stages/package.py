"""package.py name Prefix bk tex dest : GLB (2K maps), FBX LOD0-2, 4K maps, Painter mesh maps"""
import bpy,sys,os,shutil,json,glob
import numpy as np
from PIL import Image
name,pre,bk,tex,dest=sys.argv[1:6]; Image.MAX_IMAGE_PIXELS=None
for d in('textures','painter/mesh_maps','painter/layer_masks'): os.makedirs(f'{dest}/{d}',exist_ok=True)
for f in glob.glob(f'{tex}/T_*.png'): shutil.copy(f,f'{dest}/textures/')
for f in glob.glob(f'{tex}/masks/*.png'): shutil.copy(f,f'{dest}/painter/layer_masks/')
info=json.load(open(f'{bk}/info.json')); rng=np.random.default_rng(4); pal=(rng.random((256,3))*.8+.2); pal[0]=0
from scipy import ndimage as ndi
for k in info['sets']:
    L=lambda n:np.load(f'{bk}/{k}_{n}.npy',mmap_mode='r'); ids=np.asarray(L('ids')); m=ids[...,1]>.5
    ij=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True)
    def sv(a,n): Image.fromarray((np.clip(a[ij[0],ij[1]],0,1)*255+.5).astype(np.uint8)).save(f'{dest}/painter/mesh_maps/{k}_{n}.png',compress_level=3)
    ao=np.asarray(L('ao')); N=np.asarray(L('nrm'))-2; e=np.asarray(L('edge'))-2; P=np.asarray(L('pos'))-10
    sv(np.asarray(L('tnrm')),'normal_base'); sv(ao[...,0],'ambient_occlusion'); sv(np.stack([N[...,0],N[...,2],-N[...,1]],-1)*.5+.5,'world_space_normals'); sv(pal[ids[...,0].round().astype(int)],'id')
    sv(.5+np.clip(np.sqrt(((e-N)**2).sum(-1))/1.1,0,.5)*(ao[...,1]>.6)-.5*np.clip(1-ao[...,1],0,1),'curvature'); lo=P[m].min(0);hi=P[m].max(0); q=(P-lo)/(hi-lo).max(); sv(np.stack([q[...,0],q[...,2],1-q[...,1]],-1),'position')
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f'{bk}/prep.blend')); sc=bpy.context.scene; tmp=__import__('tempfile').mkdtemp()
ms=[o for o in sc.objects if o.type=='MESH']
PV=json.load(open(os.path.expanduser(f'~/kit/assets/{name}/config.json'))).get('pivots',{})      # origin of movable sets, eg a door at its hinge
from mathutils import Matrix,Vector
for o in ms:
    if o.name in PV: o.data.transform(Matrix.Translation(-Vector(PV[o.name]))); o.location=PV[o.name]
bpy.context.view_layer.update()
for o in ms:
    K=o.name.capitalize(); m=o.data.materials[0]; m.name=f'M_{pre}_{K}'; nt=m.node_tree; nt.nodes.clear(); A=nt.nodes.new; C=nt.links.new; b=A('ShaderNodeBsdfPrincipled'); u=A('ShaderNodeOutputMaterial'); C(b.outputs[0],u.inputs[0])
    def T(n,srgb=False):
        p=f'{tex}/T_{pre}_{K}_{n}.png'
        if not os.path.exists(p): return None
        im=Image.open(p).convert('RGB'); im=im.resize((2048,2048),Image.LANCZOS) if im.width>2048 else im; q=f'{tmp}/T_{pre}_{K}_{n}.jpg'; im.save(q,quality=93,subsampling=0)
        i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(q)); i.image.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; return i
    C(T('BaseColor',1).outputs[0],b.inputs['Base Color']); n=A('ShaderNodeNormalMap'); C(T('Normal').outputs[0],n.inputs['Color']); C(n.outputs[0],b.inputs['Normal'])
    s=A('ShaderNodeSeparateColor'); r=T('ORM'); C(r.outputs[0],s.inputs[0]); C(s.outputs[1],b.inputs['Roughness']); C(s.outputs[2],b.inputs['Metallic'])
    ng=bpy.data.node_groups.get('glTF Material Output') or bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree')
    if not ng.interface.items_tree: ng.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
    g=A('ShaderNodeGroup'); g.node_tree=ng; C(s.outputs[0],g.inputs[0])
    e=T('Emissive',1)
    if e: C(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2
    al=T('Opacity')
    if al:                                   # base colour + alpha in one PNG so glTF exports it as alpha blend
        im=Image.open(f'{tex}/T_{pre}_{K}_BaseColor.png').convert('RGB').resize((2048,2048),Image.LANCZOS); im.putalpha(Image.open(f'{tex}/T_{pre}_{K}_Opacity.png').convert('L').resize((2048,2048),Image.LANCZOS)); q=f'{tmp}/T_{pre}_{K}_BaseColorA.png'; im.save(q)
        i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(q)); C(i.outputs[0],b.inputs['Base Color']); C(i.outputs[1],b.inputs['Alpha']); m.surface_render_method='BLENDED'
    for a in list(o.data.attributes):
        if a.name in('mat_id','part_id','texel'): o.data.attributes.remove(a)
def sel(l):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active=l[0]
for i,r in enumerate((1,.5,.25)):
    l=[]
    for o in ms:
        c=o.copy(); c.data=o.data.copy(); sc.collection.objects.link(c); c.name=f'SM_{pre}_{o.name.capitalize()}_LOD{i}'
        if r<1: d=c.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.context.view_layer.objects.active=c; bpy.ops.object.modifier_apply(modifier='d')
        l.append(c)
    print('LOD',i,sum(len(c.data.polygons) for c in l)); sel(l)
    bpy.ops.export_scene.fbx(filepath=f'{dest}/SM_{pre}_LOD{i}.fbx',use_selection=True,mesh_smooth_type='OFF',use_tspace=True,path_mode='STRIP',axis_up='Y',axis_forward='-Z')
    if i==0: bpy.ops.export_scene.gltf(filepath=f'{dest}/SM_{pre}.glb',use_selection=True,export_image_format='AUTO',export_tangents=True); shutil.copy(f'{dest}/SM_{pre}_LOD0.fbx',f'{dest}/painter/SM_{pre}_low.fbx')
    for c in l: bpy.data.objects.remove(c)
shutil.rmtree(tmp)
