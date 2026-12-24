import sys,time; from lib import *; import mats; import turkey
try: import world
except ImportError: world=None
F={k:getattr(m,k) for m,ks in((turkey,['canakkale','bosphorus','yss','varda','malabadi']),(world,['goldengate','sydney','tower','millau','forth'])) if m for k in ks if hasattr(m,k)}
if __name__=='__main__':
    O=sys.argv[1]
    for k in sys.argv[2:]:
        t=time.time(); r=[]
        for l in(0,1,2):
            b=F[k](l); os.makedirs(f'{O}/{b.name}',exist_ok=True); r.append(b.tris()); write_glb(b,f'{O}/{b.name}/{b.name}_lod{l}.glb',(2048,1024,256)[l])
            if l==0: mats.write(b,f'{O}/{b.name}/materials')
            if l==2: write_glb(b,f'{O}/{b.name}/{b.name}_collision.glb',collision=True)
        print(k,b.name,'tris',r,'MB',[round(os.path.getsize(f'{O}/{b.name}/{b.name}_lod{l}.glb')/1e6,1) for l in(0,1,2)],f'{time.time()-t:.1f}s',flush=True)
