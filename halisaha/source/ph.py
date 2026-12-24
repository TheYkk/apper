import json,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor as T
H=os.path.expanduser('~/ph/')
def get(u,o): 
    if not(os.path.exists(o) and os.path.getsize(o)>1000): subprocess.run(['curl','-sf','-A','asset-fetch/1.0','-o',o,u],check=False)
if sys.argv[1]=='thumb':
    L=json.load(open(H+'list.json')); os.makedirs(H+'th',exist_ok=True)
    list(T(12).map(lambda n:get(L[n]['thumbnail_url'].split('?')[0]+'?width=256&height=256',H+f'th/{n}.png'),sys.argv[2:]))
else:
    os.makedirs(H+'t',exist_ok=True)
    def one(n):
        get(f'https://api.polyhaven.com/files/{n}',H+f't/{n}.json'); d=json.load(open(H+f't/{n}.json'))
        for k,s in (('Diffuse','c'),('nor_gl','n'),('arm','r')):
            if k in d: get(d[k]['2k']['jpg']['url'],H+f't/{n}_{s}.jpg')
            else: print(n,'no',k,list(d))
    list(T(8).map(one,sys.argv[2:]))
