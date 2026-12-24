#!/bin/bash
r () 
{ 
    a=$1;
    h=$2;
    shift 2;
    ( ASP=.52 OUT=h ~/kit/ws.sh $a 1700 20 $h );
    OUT=h2 ~/kit/ws.sh $a 1400 20 "$@";
    cd ~/out/$a;
    for i in 0 1 2;
    do
        mv h2_$i.png h_$((i+1)).png;
    done;
    ~/work/venv/bin/python -c "
from PIL import Image
s=Image.new('RGB',(2000,1500));
for i in range(4):
    m=Image.open(f'h_{i}.png').convert('RGB'); m.thumbnail((1000,750)); s.paste(m,(i%2*1000,i//2*750))
s.save('f.jpg',quality=88)"
}
r "$@"
