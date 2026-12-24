#!/bin/bash
# retex.sh asset : textures and package again from the finished 4K bake
A=$1; K=~/kit; D=$K/assets/$A; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); cd $O; rm -rf tex4
for s in $(python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'])"); do flock $K/.tex.lock $PY $D/texture.py bk tex4 $s --masks 2>&1 | grep -E "Error|line|done"; done
flock $K/.tex.lock $PY $K/package.py $A $PRE bk tex4 /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; flock $K/.tex.lock $PY $K/lods.py $PRE bk /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; rm -rf tex; mv tex4 tex; echo RETEX $A $(date +%T)
