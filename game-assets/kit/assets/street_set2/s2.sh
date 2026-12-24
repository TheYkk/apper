#!/bin/bash
# s2.sh <asset> width spp "view"... : test renders joined into ~/out/<asset>/s.png
A=$1; W=$2; SPP=$3; shift 3; cd ~/out/$A; [ -n "$FIN" ] && cd fin; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); rm -f r.png r_*.png
~/work/venv/bin/python ~/kit/glass/render.py bk/prep.blend tex $PRE r.png $W $SPP "$@" 2>&1 | grep -E "Error|error:"
python3 - <<P
import glob
from PIL import Image
l=[Image.open(f) for f in sorted(glob.glob('r.png')+glob.glob('r_*.png'),key=lambda f:(len(f),f))]; s=Image.new('RGB',(sum(i.width for i in l),l[0].height)); x=0
for i in l: s.paste(i,(x,0)); x+=i.width
s.save('s.png')
P
