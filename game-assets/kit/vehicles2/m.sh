#!/bin/bash
# m.sh <asset> gen|model|clay|bake|tex|shot|package|final   vehicles with moving parts (see README.md)
set -o pipefail; A=$1; ST=$2; K=~/kit; V=$K/vehicles2; D=$K/assets/$A; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); mkdir -p $O; cd $O
F='INFO|Fra:|^$|Deprec|use_nodes|^Info|Saved|Time|bpy\.'; export CFG=$D/config.json
SETS=$(python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'])" 2>/dev/null)
case $ST in
 model) $PY $D/gen.py && $K/sc.sh $D/$A.sculta $O ${3:-30};;
 clay) $PY $K/preview.py base.glb clay.png ${3:-800} 2>&1 | grep -E "objects|Error|error";;
 bake) $PY $V/mprep.py base.glb bk $D/config.json ${3:-1024} 2>&1 | grep -vE "$F";;
 tex) shift 2; M=; [ "$1" = --masks ] && { M=--masks; shift; }; printf '%s\n' ${@:-$SETS} | xargs -P${TP:-2} -I{} sh -c "NUMBA_NUM_THREADS=2 $PY $D/texture.py bk tex {} $M 2>&1 | tail -${TL:-6}";;
 shot) W=$3; SPP=$4; shift 4; rm -f r.png r_*.png; $PY $V/mrender.py bk/prep.blend tex $PRE ${OUT:-r.png} $W $SPP "$@" 2>&1 | grep -E "Error|error:"; ls $O/r*.png;;
 package) $PY $K/package.py $A $PRE bk tex /mnt/project-files/assets/$A 2>&1 | grep -E "LOD|Error|error:"; du -sh /mnt/project-files/assets/$A/;;
 final) $V/m.sh $A bake 4096; $V/m.sh $A tex --masks; mkdir -p renders; rm -f renders/*
  while read n v w e; do [ -n "$n" ] || continue; env ${e:-X=1} OUT=r_$n.png $V/m.sh $A shot ${w:-1600} 40 "$v" </dev/null >/dev/null; mv r_$n.png renders/$n.png; done < $D/views.txt
  $V/m.sh $A package; mkdir -p /mnt/project-files/assets/$A/renders; cp renders/*.png /mnt/project-files/assets/$A/renders/; echo FINAL_DONE;;
esac
[ "$ST" = look ] && { shift 2; $PY -W ignore $V/look.py $A "$@" 2>&1 | grep -E "tris|Error|error"; }
