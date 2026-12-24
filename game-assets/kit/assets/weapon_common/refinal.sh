#!/bin/bash
# refinal.sh asset : bake and texture stages use separate locks so two assets can overlap; stages of one asset stay in order
A=$1; K=~/kit; D=$K/assets/$A; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); cd $O
rm -rf bk4 tex4; flock $K/.bake.lock $PY $K/prep_new.py base.glb bk4 $D/config.json 4096 2>&1 | grep -E "Error|uv_fill|splits" || exit 1
for s in $(python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'])"); do flock $K/.tex.lock $PY $D/texture.py bk4 tex4 $s --masks 2>&1 | grep -E "Error|line|done"; done
flock $K/.tex.lock $PY $K/package.py $A $PRE bk4 tex4 /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; flock $K/.tex.lock $PY $K/lods.py $PRE bk4 /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; rm -rf bk tex; mv bk4 bk; mv tex4 tex; echo REFINAL $A $(date +%T)
