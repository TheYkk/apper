"""uvcheck.py asset... : share of UV area covered twice, and which parts it belongs to"""
import bpy,sys,os,json
import numpy as np
from PIL import Image,ImageDraw
S=2048
for a in sys.argv[1:]:
    bk=a if '/' in a else os.path.expanduser(f'~/out/{a}/bk'); bpy.ops.wm.open_mainfile(filepath=f'{bk}/prep.blend'); parts=json.load(open(f'{bk}/info.json'))['parts'] if os.path.exists(f'{bk}/info.json') else [str(i) for i in range(999)]
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); T=uv.reshape(-1,3,2)*S; pid=np.empty(len(T),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); pid=pid.astype(int)
        cnt=np.zeros((S,S),np.uint8); own=np.zeros((S,S),np.int32); bad={}
        for i,t in enumerate(T):
            x0,y0=np.floor(t.min(0)).astype(int); x1,y1=np.ceil(t.max(0)).astype(int); 
            if x1<=x0 or y1<=y0: continue
            X,Y=np.meshgrid(np.arange(max(x0,0),min(x1,S))+.5,np.arange(max(y0,0),min(y1,S))+.5); (ax,ay),(bx,by),(cx,cy)=t; d=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
            if abs(d)<1e-9 or not X.size: continue
            u=((X-ax)*(cy-ay)-(cx-ax)*(Y-ay))/d; v=((bx-ax)*(Y-ay)-(X-ax)*(by-ay))/d; m=(u>1e-4)&(v>1e-4)&(u+v<1-1e-4); s=np.s_[max(y0,0):min(y1,S),max(x0,0):min(x1,S)]
            h=m&(cnt[s]>0); n=int(h.sum())
            if n: 
                k=parts[pid[i]-1]; bad[k]=bad.get(k,0)+n
            cnt[s]+=m.astype(np.uint8)
        print(a,o.name,'overlap %.3f%%'%(100*(cnt>1).sum()/(cnt>0).sum()),sorted(bad.items(),key=lambda q:-q[1])[:8],flush=True)
