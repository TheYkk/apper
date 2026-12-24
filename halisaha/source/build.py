import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import designs,core,paint
from multiprocessing import Pool
OUT=os.path.expanduser('~/halisaha/out/')
def one(a):
    i,l=a; n,f=designs.ALL[i]; core.LOD=l; g=core.Mesh(); f(g); g.finalize(); T=g.tris(); atl=paint.run(g,l,i+1,{8:'sea',9:'moss'}.get(i,'')); d=OUT+f'halisaha_{n}/'; os.makedirs(d,exist_ok=True); t,s=core.write(g,d+f'halisaha_{n}_LOD{l}.glb',f'halisaha_{n}',l,atl); return n,l,T,round(s/1e6,1),len(g.b),len(g.lights),{k:(round(v['d']),v['n']) for k,v in atl.items()}
if __name__=='__main__':
    ids=[int(x)-1 for x in sys.argv[1].split(',')] if len(sys.argv)>1 else range(10); lods=[int(x) for x in sys.argv[2]] if len(sys.argv)>2 else (0,1,2)
    with Pool(3,maxtasksperchild=1) as p: [print(*r,flush=True) for r in p.imap_unordered(one,[(i,l) for i in ids for l in lods])]
