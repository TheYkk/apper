"""uvcheck.py prep.blend : reports UV overlap per set (fraction of covered texels hit by more than one island)"""
import bpy,sys,os,numpy as np
from PIL import Image,ImageDraw
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); S=2048
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2); n=len(uv)
    # islands by shared uv coordinates
    key=np.unique((uv.reshape(-1,2)*1e5).round().astype(np.int64),axis=0,return_inverse=True)[1].ravel().reshape(-1,3); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    r=np.concatenate([key[:,0],key[:,1]]);c=np.concatenate([key[:,1],key[:,2]]); k=key.max()+1; _,lab=connected_components(coo_matrix((np.ones(len(r)),(r,c)),shape=(k,k))); isl=lab[key[:,0]]
    im=Image.new('I',(S,S),0); d=ImageDraw.Draw(im); own=np.zeros((S,S),np.int32); over=0
    pid=np.empty(n,np.float32); me.attributes['part_id'].data.foreach_get('value',pid)
    bad={}
    for L in np.unique(isl):
        t=np.flatnonzero(isl==L); p=uv[t]*S; lo=np.floor(p.min((0,1))).astype(int)-1; hi=np.ceil(p.max((0,1))).astype(int)+2; w,h=hi-lo; m=Image.new('1',(int(w),int(h))); dd=ImageDraw.Draw(m)
        for q in p: dd.polygon([tuple(v-lo) for v in q],fill=1,outline=None)
        e1=p[:,1]-p[:,0]; e2=p[:,2]-p[:,0]; A=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]).sum()/2; cov=np.asarray(m).sum()
        if A>cov*1.02+150: print('  SELF OVERLAP',o.name,'part',int(pid[t[0]]),'area',int(A),'covered',int(cov))
        a=np.asarray(m); x0,y0=max(lo[0],0),max(lo[1],0); a=a[y0-lo[1]:,x0-lo[0]:]; s=own[y0:y0+a.shape[0],x0:x0+a.shape[1]]; a=a[:s.shape[0],:s.shape[1]]; ov=a&(s>0); c=int(ov.sum()); over+=c
        if c>60: bad[(int(pid[t[0]]),int(np.bincount(own_p[s[ov]]).argmax()) if 0 else int(np.bincount(s[ov]).argmax()))]=c
        s[a]=int(pid[t[0]])
    print(o.name,'islands',len(np.unique(isl)),'overlap %.3f%%'%(100*over/max((own>0).sum(),1)),'worst part pairs',sorted(bad.items(),key=lambda x:-x[1])[:6])
