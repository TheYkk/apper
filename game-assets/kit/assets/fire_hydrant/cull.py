"""cull.py in.glb out.glb : delete faces that no straight line from outside can reach (nested solids, pad underside)."""
import bpy,bmesh,sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
src,out=sys.argv[1:3]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
O=[o for o in bpy.context.scene.objects if o.type=='MESH']; V=[];F=[]
for o in O:
    if o.data.users>1: o.data=o.data.copy()
    M=o.matrix_world.copy(); o.parent=None; o.data.transform(M); o.matrix_world.identity(); n=len(V); V+=[v.co[:] for v in o.data.vertices]; F+=[[i+n for i in p.vertices] for p in o.data.polygons]
T=BVHTree.FromPolygons(V,F); rng=np.random.default_rng(2); D=rng.normal(size=(400,3)); D/=np.linalg.norm(D,axis=1)[:,None]; D=D[D[:,2]>-.35]; D=[Vector(d) for d in D]
BC=[(1/3,1/3,1/3)]+[(a,b,1-a-b) for a in(.04,.3,.6,.92) for b in(.04,.3,.6,.92) if a+b<=.965]
def seen(p,n):
    p=p+n*4e-5
    for d in D:
        if d.dot(n)>.03 and T.ray_cast(p,d)[0] is None: return True
    return False
tot=cut=0
for o in O:
    b=bmesh.new(); b.from_mesh(o.data); dl=[]
    for f in b.faces:
        tot+=1; vs=[v.co for v in f.verts]; n=f.normal
        if n.length<.5: continue
        if n.z<-.9 and f.calc_center_median().z<.002 or not any(seen(vs[0]*a+vs[1]*c+vs[2]*e,n) for a,c,e in BC): dl.append(f)
    cut+=len(dl); bmesh.ops.delete(b,geom=dl,context='FACES'); b.to_mesh(o.data); b.free()
    if not o.data.polygons: bpy.data.objects.remove(o)
print('CULL',tot,'->',tot-cut)
bpy.ops.export_scene.gltf(filepath=out,export_yup=True)
