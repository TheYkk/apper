#!/bin/bash
# fin.sh <asset> <hero aspect> "<hero view>" "<close view>"... : 4K bake, textures with masks, package (moving parts, LODs), renders, UV audit. Queue-safe.
# SKIPBAKE=1 only textures changed; RENDERONLY=1 new pictures only
exec 9>~/out/.q.lock; flock 9
export PATH=~/work/venv/bin:$PATH; A=$1; ASP_=$2; H=$3; shift 3; S=~/kit/assets/fence_common; K=~/kit; PY=python; D=/mnt/project-files/assets/$A; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))")
if [ -z "$RENDERONLY" ]; then
 [ -n "$SKIPBAKE" ] || { rm -rf ~/out/$A/fin/bk; $S/b.sh $A 4096; }; rm -rf ~/out/$A/fin/tex; FIN=1 P=${P:-2} $K/assets/street_set2/t2.sh $A --masks
 cd ~/out/$A/fin; mkdir -p $D/renders; $PY $K/package.py $A $PRE bk tex $D 2>&1 | grep -E "^LOD|Error|error:"; $PY $K/lods.py $PRE bk $D 2>&1 | grep -E "^LOD|Error"
fi
cd ~/out/$A/fin; rm -f h.png c*.png
ASP=$ASP_ $PY $K/glass/render.py bk/prep.blend tex $PRE h.png ${W:-1200} 32 "$H" 2>&1 | grep -E "Error|error:"; cp h.png $D/renders/hero.png
[ $# -gt 0 ] && { ASP=.75 $PY $K/glass/render.py bk/prep.blend tex $PRE c.png 1100 24 "$@" 2>&1 | grep -E "Error|error:"; i=1; for f in $(ls c.png c_*.png 2>/dev/null | sort -V); do cp $f $D/renders/close_$i.png; i=$((i+1)); done; }
R=/mnt/project-files/kit/assets; mkdir -p $R/$A $R/fence_common; cp $K/assets/$A/*.* $R/$A/; cp $S/*.* $R/fence_common/
[ -n "$RENDERONLY" ] || { $PY $K/uvaudit.py $D/SM_$PRE.glb | tail -4; $PY $K/assets/scifi_kit2/audit.py $D/SM_$PRE.glb; }; echo FINISHED $A
