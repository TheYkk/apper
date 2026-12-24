"""Builds the shared texture library from Poly Haven scans (CC0): colour-normalised, ORM packed, plus rivet/lane compositing and the grunge mask."""
import numpy as np,sys; from PIL import Image; from scipy import ndimage as nd
import textures as T; from textures import noise,normal,N,O
S='/home/user/br/ph2/'
def L(n,m,mode='RGB'): return np.asarray(Image.open(f'{S}{n}_{m}.jpg').convert(mode).resize((N,N),Image.LANCZOS)).astype(np.float32)/255
def out(name,a,n,o,q=90):
    f=lambda x:Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)); f(a).save(O+name+'_alb.jpg',quality=q,subsampling=0); f(n).save(O+name+'_nrm.jpg',quality=92,subsampling=0); f(o).save(O+name+'_orm.jpg',quality=88); print(name,a.mean((0,1)).round(2),flush=True)
def stdset(name,src,target,flat=.55,sat=1.,rough=None):
    a=L(src,'Diffuse'); low=np.dstack([nd.zoom(nd.gaussian_filter(np.asarray(Image.fromarray((a[...,c]*255).astype(np.uint8)).resize((256,256)))/255.,40,mode='wrap'),8,order=1) for c in range(3)]) # remove low-frequency blotches that reveal the tiling
    m=a.mean((0,1)); a=a*(1-flat+flat*m/np.maximum(low,.02)); g=a.mean(2,keepdims=True); a=g+(a-g)*sat; a=a*np.array(target)/a.mean((0,1))
    r=L(src,'Rough','L'); ao=L(src,'AO','L'); r=np.clip(r if rough is None else r*rough/r.mean(),0,1); out(name,a,L(src,'nor_gl'),np.dstack([ao,r,0*r]))
def paintset(name,src,rivet):
    a=L(src,'Diffuse').mean(2); a=a/np.maximum(nd.gaussian_filter(a,120,mode='wrap'),.02); a=.88*np.clip(1+.55*(a-1),.55,1.12); n=L(src,'nor_gl')*2-1; r=L(src,'Rough','L'); r=np.clip(.42+.8*(r-r.mean()),.2,.95); ao=np.ones((N,N),np.float32)
    if rivet:
        T.paint('_rv',1); rn=np.asarray(Image.open(O+'_rv_nrm.jpg')).astype(np.float32)/127.5-1; ra=np.asarray(Image.open(O+'_rv_alb.jpg').convert('L')).astype(np.float32)/255; n=n+rn*[1.2,1.2,0]; a=a*np.clip(ra/ra.mean(),.6,1.05); ao=np.asarray(Image.open(O+'_rv_orm.jpg')).astype(np.float32)[...,0]/255
    n/=np.linalg.norm(n,axis=2,keepdims=True); out(name,np.dstack([a]*3)*[1,.995,.985],n*.5+.5,np.dstack([ao,r,0*r]))
def grunge():
    n=1024; c=lambda x,lo,hi:np.clip((x-lo)/(hi-lo),0,1)
    fb=c(noise(n,2,500,1,1.15),-2.2,2.2); st=c(noise(n,3,400,2,.75,.12,1.)+.5*noise(n,2,40,3,1),-2.4,2.4); r=np.random.default_rng(3); from scipy.spatial import cKDTree
    p=r.uniform(0,n,(420,2)); R=r.uniform(4,26,420); q=np.stack(np.mgrid[0:n,0:n],2).reshape(-1,2); d,i=cKDTree(p,boxsize=n).query(q,k=3,workers=4); sp=(np.clip(1-d/R[i],0,1).max(1)).reshape(n,n)*(.6+.8*c(noise(n,20,400,5,.6),-2,2))
    Image.fromarray((np.dstack([fb,st,np.clip(sp,0,1)])*255).astype(np.uint8)).save(O+'grunge.png')
def road(name,w,lanes_,ln=48.):
    H,W=4096,2048; A=[np.asarray(Image.open(O+'asphalt'+k+'.jpg')) for k in('_alb','_nrm','_orm')]; ix=(np.arange(W)/W*w/3.*N).astype(int)%N; iy=(np.arange(H)/H*16*N).astype(int)%N; g=np.ix_(iy,ix); a=A[0][g].astype(np.float32)/255; n=A[1][g]; o=A[2][g].astype(np.float32)/255
    X=(np.arange(W)+.5)/W*w; Y=(np.arange(H)+.5)/H*ln; r=np.random.default_rng(len(name)); z=lambda lo,hi,s,ax,ay:nd.zoom(noise(1024,lo,hi,s,1.,ax,ay),(4,2),order=1)
    wear=z(8,400,7,1,1); lon=z(2,200,8,1,.05*0+1); lng=z(2,300,9,.04,1) ; a*=(1+.05*z(1,8,10,1,1)+.05*lng)[...,None]
    lines=sorted(set(q[0] for q in lanes_)); gaps=[(u+v)/2 for u,v in zip(lines[:-1],lines[1:]) if 2.4<v-u<4.8]
    for c in gaps:                                                    # polished wheel tracks and the oil line of every lane
        for d in(-.85,.85): k=np.exp(-((X-c-d)/.28)**2)[None]*(.75+.25*lng); a*=(1-.17*k)[...,None]; o[...,1]*=(1-.22*k)
        k=np.exp(-((X-c)/.22)**2)[None]*np.clip(.5+.4*lon,0,1); a*=(1-.13*k)[...,None]
    for i in range(5):                                                # saw-cut repair patches
        c=r.choice(gaps) if gaps else w/2; y=r.uniform(3,ln-9); h=r.uniform(1.5,6); hw=r.uniform(.7,1.7); m=((abs(X-c)<hw)[None]&((Y>y)&(Y<y+h))[:,None]); e=((abs(X-c)<hw+.04)[None]&((Y>y-.04)&(Y<y+h+.04))[:,None])&~m; a[m]*=r.choice([.80,.86,1.12]); a[e]*=.45
    for y in(12.,36.): m=abs(Y-y)<.035; a[m]*=.5                       # paving joints
    cr=np.abs(z(2,50,11,1,1)); k=np.clip(1-cr/.010,0,1)*(z(1,6,12,1,1)>.75); k=nd.gaussian_filter(k,1.6); a*=(1-.6*np.clip(k*1.6,0,1))[...,None]
    for y,ww,on,per,col in lanes_:
        mx=np.clip((ww/2-np.abs(X-y))/(w/W)+.5,0,1)[None]; my=np.ones(H) if not on else ((Y%per)<on).astype(float); k=(mx*my[:,None]*np.clip(.90-.55*np.clip(wear-.55,0,1.2),0,1))[...,None]; a=a*(1-k)+np.array(col)*(.92+.05*wear[...,None])*k; o[...,1]=o[...,1]*(1-k[...,0])+.55*k[...,0]
    f=lambda x:Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)); f(a).save(O+name+'_alb.jpg',quality=88,subsampling=0); Image.fromarray(n).save(O+name+'_nrm.jpg',quality=86); f(o).save(O+name+'_orm.jpg',quality=85); print(name,flush=True)
J={'stone':lambda:(stdset('granite','medieval_blocks_03',(.60,.58,.55),.6,.7),stdset('rockface','sandstone_blocks_05',(.62,.585,.53),.6,.9),stdset('portland','sandstone_blocks_08',(.68,.64,.56),.5,.7)),
 'stone2':lambda:(stdset('greystone','white_sandstone_bricks_03',(.61,.55,.45),.85,.9),stdset('slate','roof_slates_02',(.33,.35,.385),.5,.5),stdset('concrete','concrete_wall_008',(.70,.69,.655),.6,.8)),
 'misc':lambda:(stdset('asphalt','asphalt_04',(.285,.285,.29),.6,.3,.88),stdset('ballast','gravel_floor_02',(.40,.375,.34),.3,1.),stdset('rust','rust_coarse_01',(.40,.225,.13),.4),grunge()),
 'paint':lambda:(paintset('paint','green_metal_rust',0),paintset('rivet','blue_metal_plate',1)),
 'roads':lambda:[road(k,w,l) for k,(w,_,l) in T.ROADS.items()]}
for k in sys.argv[1:]: J[k]()
