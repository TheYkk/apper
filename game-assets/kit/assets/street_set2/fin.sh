#!/bin/bash
# fin.sh <asset> <hero aspect> "<hero view>" "<close view>"... : 4K bake, textures with masks, package, LODs, renders, recipe copy, UV audit
# SKIPBAKE=1 only textures changed; RENDERONLY=1 new pictures only
A=$1; ASP_=$2; H=$3; shift 3; S=~/kit/assets/street_set2; K=~/kit; PY=~/work/venv/bin/python; D=/mnt/project-files/assets/$A; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))")
if [ -z "$RENDERONLY" ]; then
 [ -n "$SKIPBAKE" ] || $S/b2.sh $A 4096; cd ~/out/$A/fin; FIN=1 P=${P:-2} $S/t2.sh $A --masks
 mkdir -p $D/renders; $PY $K/glass/package.py $A $PRE bk tex $D 2>&1 | grep -E "Error|error:"; $PY $K/lods.py $PRE bk $D 2>&1 | grep -E "^LOD|Error"
fi
cd ~/out/$A/fin; rm -f h.png c*.png
ASP=$ASP_ $PY $K/glass/render.py bk/prep.blend tex $PRE h.png ${W:-1200} 24 "$H" 2>&1 | grep -E "Error|error:"; cp h.png $D/renders/hero.png
[ $# -gt 0 ] && { ASP=.75 $PY $K/glass/render.py bk/prep.blend tex $PRE c.png 1100 20 "$@" 2>&1 | grep -E "Error|error:"; i=1; for f in $(ls c.png c_*.png 2>/dev/null | sort -V); do cp $f $D/renders/close_$i.png; i=$((i+1)); done; }
R=/mnt/project-files/kit/assets; mkdir -p $R/$A $R/street_set2; cp $K/assets/$A/* $R/$A/; cp $S/* $R/street_set2/ 2>/dev/null
[ -n "$RENDERONLY" ] || $PY $K/uvaudit.py $D/SM_$PRE.glb; echo FINISHED $A
