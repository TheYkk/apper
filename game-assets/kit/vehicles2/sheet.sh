#!/bin/bash
# sheet.sh asset W SPP views... : test renders joined into ~/out/<a>/t.jpg
A=$1; W=$2; S=$3; shift 3; ~/kit/vehicles2/m.sh $A shot $W $S "$@" | grep -i error; cd ~/out/$A; ~/work/venv/bin/python - <<'P'
from PIL import Image; import glob
L=sorted(glob.glob('r_[0-9]*.png'),key=lambda p:int(p[2:-4])) or ['r.png']; I=[Image.open(p).convert('RGB') for p in L]; w,h=I[0].size; k=2 if len(I)>1 else 1; S=Image.new('RGB',(w*k,h*((len(I)+k-1)//k))); [S.paste(m,(i%k*w,i//k*h)) for i,m in enumerate(I)]; S.save('t.jpg',quality=88)
P
