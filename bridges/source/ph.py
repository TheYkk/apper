"""ph.py outdir res maps names...  : download Poly Haven maps (CC0) with md5 check"""
import sys,json,subprocess,os,hashlib
from concurrent.futures import ThreadPoolExecutor as T
o,res,maps,*names=sys.argv[1:]; os.makedirs(o,exist_ok=True)
get=lambda u:subprocess.run(['curl','-sf','-m','90','-A','texture-fetch',u],capture_output=True).stdout
def job(n):
    r=[]
    try: j=json.loads(get('https://api.polyhaven.com/files/'+n))
    except Exception as e: return n,'NO API'
    for m in maps.split(','):
        if m not in j: r.append('no '+m); continue
        q=j[m][res]['jpg']; b=get(q['url']); ok=hashlib.md5(b).hexdigest()==q['md5']; r.append(ok)
        if ok: open(f'{o}/{n}_{m}.jpg','wb').write(b)
    return n,r
print(*[x for x in T(8).map(job,names) if x[1]!=[True]*len(maps.split(','))],sep='\n')
