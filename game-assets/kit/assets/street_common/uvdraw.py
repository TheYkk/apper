"""uvdraw.py prep.blend out.png : UV layout picture"""
import bpy,sys,os,numpy as np
from PIL import Image,ImageDraw
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); ims=[]
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)*900; pid=np.empty(len(uv),np.float32); me.attributes['part_id'].data.foreach_get('value',pid)
    im=Image.new('RGB',(900,900)); d=ImageDraw.Draw(im)
    for q,p in zip(uv,pid): c=int(p)*7919; d.polygon([(a,900-b) for a,b in q],fill=(80+c%170,80+c//7%170,80+c//31%170))
    ims.append(im)
s=Image.new('RGB',(910*len(ims),900),(255,0,0)); [s.paste(i,(910*k,0)) for k,i in enumerate(ims)]; s.save(sys.argv[2])
