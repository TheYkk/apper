"""prep4.py: runs the shared ../../prep.py with two extra options for thin wires, bars and scrolls:
"smooth":{"<part regex>":degrees}  sharp angle per part. Without it every side of a 5-sided wire becomes its own hard-edged UV strip.
"grid":{"<part regex>":[dx,dy,dz,x0,y0,z0]}  cuts UV islands of those parts at this 3D grid (0 = no cut on that axis), so zigzag wires unfold into short straight strips."""
import os,re
p=os.path.expanduser('~/kit/prep.py'); s=open(p).read()
a='sh=len(e.link_faces)!=2 or e.calc_face_angle(4)>SHARP'; assert s.count(a)==1
s=s.replace(a,'sh=len(e.link_faces)!=2 or e.calc_face_angle(4)>SMO.get(e.link_faces[0][PIDL],SHARP)')
b='def seams(bm):\n'; assert s.count(b)==1
s=s.replace(b,b+"    global PIDL,SMO; PIDL=bm.faces.layers.float.get('part_id'); SMO={float(i+1):math.radians(next(v for rx,v in cfg.get('smooth',{}).items() if re.match(rx,n))) for i,n in enumerate(parts) if any(re.match(rx,n) for rx in cfg.get('smooth',{}))}\n")
b='        e.seam=sh; e.smooth=not sh\n'; assert s.count(b)==1
s=s.replace(b,b+"        if not sh and GRD:\n            g=GRD.get(e.link_faces[0][PIDL])\n            if g: e.seam=any(d and math.floor((e.link_faces[0].calc_center_median()[i]-o)/d)!=math.floor((e.link_faces[1].calc_center_median()[i]-o)/d) for i,(d,o) in enumerate(zip(g[:3],g[3:])))\n")
s=s.replace("global PIDL,SMO;","global PIDL,SMO,GRD; GRD={float(i+1):next(v for rx,v in cfg.get('grid',{}).items() if re.match(rx,n)) for i,n in enumerate(parts) if any(re.match(rx,n) for rx in cfg.get('grid',{}))};")
b="                if len(fs)<3: continue\n                p=np.array"; assert s.count(b)==1
s=s.replace(b,"                if len(fs)<3 or fs[0][bm.faces.layers.float.get('part_id')] in SMO: continue\n                p=np.array")
exec(compile(s,p,'exec'))
