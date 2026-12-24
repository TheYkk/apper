import sys,time,importlib,json,os
from kit import *
MODS=['ankara','istanbul','istanbul2','anatolia','europe','world']
def registry():
    R={}
    for m in MODS:
        if os.path.exists(m+'.py'): R.update({k:(m,f) for k,f in importlib.import_module(m).ALL.items()})
    return R
OUT=os.environ.get('LMOUT','/home/user/lm/out')
def build(name,lods=(0,)):
    f=registry()[name][1]; r={}
    for l in lods:
        t=time.time(); b=B(l); f(b); b.unfight() if l<2 else 0; n,lo,hi=b.stats(); sub='models' if l==0 else f'lod{l}'
        sz=b.save(f'{OUT}/{sub}/{name}.glb',name)
        r[l]=dict(tris=n,size=[round(float(x),1) for x in hi-lo],height=round(float(hi[2]),2),bbox=[lo.round(2).tolist(),hi.round(2).tolist()],mb=round(sz/1e6,2)); print(name,l,n,r[l]['size'],'top',r[l]['height'],r[l]['mb'],'MB',round(time.time()-t,1),'s',flush=True)
    return r
if __name__=='__main__':
    a=sys.argv[1:]; lods=(0,1,2) if '--lods' in a else (0,); a=[x for x in a if x[0]!='-']
    R=registry(); names=[n for n in R if not a or n in a or R[n][0] in a]
    import multiprocessing as mp, traceback
    def safe(n):
        try: return n,build(n,lods)
        except Exception as e: traceback.print_exc(); return n,None
    with mp.get_context('fork').Pool(4) as p: res=dict(p.map(safe,names,chunksize=1))
    if lods!=(0,): 
        json.dump({k:v for k,v in res.items()},open('stats.json','w'))
    print('FAILED',[k for k,v in res.items() if not v])
