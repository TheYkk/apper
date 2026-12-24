#!/bin/bash
# ret1.sh asset set : redo the textures of one set only, keep the others, package again
A=$1; K=~/kit; D=$K/assets/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); cd ~/out/$A; rm -rf tex4; cp -r tex tex4
$PY $D/texture.py bk tex4 $2 --masks 2>&1 | grep -E "Error|line|done"
$PY $K/package.py $A $PRE bk tex4 /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; $PY $K/lods.py $PRE bk /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; rm -rf tex; mv tex4 tex; echo RET1 $A $(date +%T)
