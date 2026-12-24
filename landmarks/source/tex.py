import json,subprocess,os,concurrent.futures as cf,numpy as np
from PIL import Image
from materials import MATS
lin=lambda x:np.where(x>.04045,((x+.055)/1.055)**2.4,x/12.92); srgb=lambda x:np.where(x>.0031308,1.055*np.clip(x,1e-9,None)**(1/2.4)-.055,x*12.92)
# name: (slug, desaturate 0..1, contrast)
SRC=dict(ashlar=('sandstone_blocks_08',.55,1.2),marble=('marble_01',.75,.75),travertine=('marble_01',.15,1.0),sandstone=('sandstone_blocks_04',.35,1),blocks=('sandstone_blocks_05',.35,.8),greystone=('medieval_blocks_03',.7,.8),rubble=('rough_block_wall',.4,.8),brick=('large_red_bricks',.1,.8),brick_old=('castle_brick_02_red',.1,.8),rooftile=('clay_roof_tiles_02',.1,.9),concrete=('concrete_wall_008',.7,1),plaster=('white_plaster_02',.6,.5),sheet=('blue_metal_plate',.95,.7),patina=('green_metal_rust',.3,.8),slate=('roof_slates_02',.6,.9),whitetile=('long_white_tiles',.4,.6),paving=('rectangular_paving',.4,1.2),paving_grey=('large_floor_tiles_02',.6,1),paving_red=('red_sandstone_pavement',.3,1),asphalt=('asphalt_02',.6,.8),grass=('leafy_grass',0,.8),rock=('rock_wall_08',.5,.8),wood=('dark_wooden_planks',.2,1.2))
# material -> (texture, metres per tile)
M=dict(limestone=('ashlar',3),limestone_grey=('ashlar',3),marble=('marble',3),marble_grey=('marble',3),marble_red=('marble',3),travertine=('travertine',3),travertine_beige=('travertine',3),sandstone=('sandstone',3),sandstone_red=('sandstone',3),blocks=('blocks',4),pyramid=('blocks',7),rubble=('rubble',3.5),basalt=('greystone',2.5),tuff=('blocks',3),brick=('brick',2),brick_red=('brick_old',1.5),rooftile=('rooftile',2.5),concrete=('concrete',4),concrete_white=('concrete',4),plaster_white=('plaster',3),plaster_pink=('plaster',3),plaster_yellow=('plaster',3),plaster_grey=('plaster',3),lead=('sheet',2.5),copper_green=('patina',2),slate=('slate',3),sail_tile=('whitetile',2.4),iron_brown=('sheet',2.5),steel=('sheet',3),alu=('sheet',3),alu_dark=('sheet',3),paint_white=('plaster',4),bronze=('sheet',2),paving=('paving',3),paving_grey=('paving_grey',3),paving_red=('paving_red',3),asphalt=('asphalt',4),grass=('grass',4),rock=('rock',5),wood=('wood',2))
NS=dict(steel=.25,alu=.25,alu_dark=.3,paint_white=.3,bronze=.4,iron_brown=.4,lead=.7,marble=.7,marble_grey=.7)
os.makedirs('raw',exist_ok=True); O='out/textures'; os.makedirs(O,exist_ok=True)
def job(kv):
    n,(slug,ds,ct)=kv; f=json.loads(subprocess.check_output(['curl','-s','-A','asset-tool/1.0',f'https://api.polyhaven.com/files/{slug}'])); im={}
    for k,key in(('diff','Diffuse'),('nor','nor_gl'),('arm','arm')):
        p=f'raw/{slug}_{k}.jpg'
        if not os.path.exists(p): subprocess.run(['curl','-s','-A','asset-tool/1.0','-o',p,f[key]['2k']['jpg']['url']],check=True)
        im[k]=Image.open(p).convert('RGB')
    a=lin(np.asarray(im['diff'],np.float32)/255); g=a@np.array([.2126,.7152,.0722],np.float32); a=a+(g[...,None]-a)*ds; mu=a.mean((0,1)); a=mu+(a-mu)*ct; a=np.clip(a/ (np.percentile(a,99.2)+1e-6)*.93,0.004,1); mean=a.mean((0,1)).tolist()
    Image.fromarray((srgb(a)*255+.5).astype(np.uint8)).save(f'{O}/{n}_diff.jpg',quality=90); im['nor'].save(f'{O}/{n}_nor.jpg',quality=92)
    r=np.array(im['arm'].resize((1024,1024),Image.LANCZOS)); rm=float(r[...,1].mean()/255); r[...,2]=255; Image.fromarray(r).save(f'{O}/{n}_arm.jpg',quality=90); return n,mean,rm
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as e: R={n:(m,r) for n,m,r in e.map(job,SRC.items())}
    out={}
    for k,(t,s) in M.items():
        m,r=R[t]; c=MATS[k]['color']; tint=[c[i]/m[i] for i in range(3)]; mx=max(tint); tint=[round(min(1,x/max(1,mx)),4) for x in tint]
        out[k]=dict(tex=t,scale=s,tint=tint,rf=round(min(1,MATS[k]['rough']/r),3),nscale=NS.get(k,1))
        if mx>1.02: print(k,'darker than target by',round(mx,2))
    json.dump(out,open('texmap.json','w'),indent=1)
