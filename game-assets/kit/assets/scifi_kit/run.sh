#!/bin/bash
# run.sh <asset> <stage> [size]   stages: model | clay | bake | tex | shot "<view>" ... | package
# heavy stages share one lock so parallel agents do not overload the machine
set -o pipefail; A=$1; ST=$2; K=~/kit; D=$K/assets/$A; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); mkdir -p $O; cd $O
F='INFO|Fra:|^$|Deprec|use_nodes|^Info|Saved|Time|bpy\.'; L="flock $K/.cpu.lock"
[ -n "$NL" ] && L=   # NL=1: quick test runs skip the lock
case $ST in
 model) $K/sc.sh $D/$A.sculta $O ${3:-30};;
 clay) $PY $K/preview.py base.glb clay.png ${3:-800} 2>&1 | grep -E "objects|Error|error";;
 bake) $L $PY $K/assets/scifi_kit/prep.py base.glb bk $D/config.json ${3:-1024} 2>&1 | grep -vE "$F";;
 tex) for s in $(python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'])"); do $L $PY $D/texture.py bk tex $s $3 2>&1 | tail -20; done;;
 shot) W=$3; SPP=$4; shift 4; rm -f r*.png; $L $PY $K/assets/scifi_kit/render.py bk/prep.blend tex $PRE r.png $W $SPP "$@" 2>&1 | grep -E "Error|error:"; ls $O/r*.png;;
 package) $L $PY $K/assets/scifi_kit/package.py $A $PRE bk tex /mnt/project-files/assets/$A 2>&1 | grep -E "LOD|Error|error:"; $L $PY $K/lods.py $PRE bk /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; du -sh /mnt/project-files/assets/$A/;;
esac
