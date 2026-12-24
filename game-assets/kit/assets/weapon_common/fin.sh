#!/bin/bash
# fin.sh asset : gen, model, 4K bake, textures with masks (sets in parallel), package, LODs, UV audit. One asset at a time (lock). SKIPBAKE=1 redoes textures and package only
A=$1; K=~/kit; D=$K/assets/$A; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); exec 8>$K/.fin.lock; flock 8; cd $O
if [ -z "$SKIPBAKE" ]; then rm -f DONE; (cd $D && $PY gen.py) || exit 1; $K/run.sh $A model | grep -iE "err"; python3 $K/tris.py $A; rm -rf bk4; $PY $K/prep.py base.glb bk4 $D/config.json 4096 2>&1 | grep -E "Error|uv_fill|overlap spl" || exit 1; else rm -rf bk4; mv bk bk4; fi
rm -rf tex4; for s in $(python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'])"); do $PY $D/texture.py bk4 tex4 $s --masks 2>&1 | grep -vE "^base" & done; wait
rm -rf bk tex; mv bk4 bk; mv tex4 tex; $PY $K/package.py $A $PRE bk tex /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; $PY $K/lods.py $PRE bk /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"
$PY $K/uvaudit.py /mnt/project-files/assets/$A/SM_$PRE.glb 2>&1 | head -12; echo FINISHED $A $(date +%T)
