import numpy as np,sys,json
from PIL import Image
bk=sys.argv[1]; ims=[]
for k in sys.argv[2:]:
    a=np.load(f'{bk}/{k}_ids.npy')[...,1].round().astype(int); r=np.random.default_rng(1).random((2000,3))*.8+.2; r[0]=0; ims.append((r[a%2000]*255).astype(np.uint8)[::2,::2])
    p=json.load(open(f'{bk}/info.json'))['parts']; c=np.bincount(a.ravel()); o=np.argsort(-c)[:14]; print(k,(a>0).mean(),[(p[i-1] if i else '-',int(c[i])) for i in o])
Image.fromarray(np.hstack(ims)).save('/tmp/uv.png')
