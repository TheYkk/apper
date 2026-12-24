#!/bin/bash
# run.sh <asset> <stage> [size]   stages: model | clay | bake | tex | shot "<view>" ... | package
# heavy stages share one lock so parallel agents do not overload the machine
set -o pipefail; A=$1; ST=$2; K=~/kit; D=$K/assets/$A; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); mkdir -p $O; cd $O
[ -n "$NOLOCK" ] && NL=1; F='INFO|Fra:|^$|Deprec|use_nodes|^Info|Saved|Time|bpy\.'; L="flock $K/.cpu.lock"; [ -n "$NL" ] && L=""
case $ST in
 model) $K/sc.sh $D/$A.sculta $O 400 | grep -E "ERR|WARN|error|line" | cut -c1-900; ls -la $O/base.glb | cut -c20-80;;
 clay) $L $PY $K/preview.py base.glb clay.png ${3:-800} 2>&1 | grep -E "objects|Error|error";;
 bake) $L $PY $K/home/prep.py base.glb bk $D/config.json ${3:-1024} 2>&1 | grep -vE "$F";;
 tex) [ -n "$PAR" ] || PAR=$([ "$(python3 -c "import json;print(json.load(open('bk/info.json'))['size'])")" -gt 2048 ] && echo 2 || echo 4)   # texture sets in parallel, 2 at a time at 4K
   python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'],sep='\n')" | grep -E "${SETS:-.}" | $L xargs -P $PAR -I{} sh -c "$PY $D/texture.py bk tex {} $3 > tex_{}.log 2>&1; echo \"[{}] \$(tail -n 4 tex_{}.log | tr '\n' ' ')\"";;
 shot) W=$3; SPP=$4; shift 4; rm -f r*.png; $L $PY $K/home/render.py bk/prep.blend tex $PRE r.png $W $SPP "$@" 2>&1 | grep -E "Error|error:"; ls $O/r*.png;;
 package) $L $PY $K/home/package.py $A $PRE bk tex /mnt/project-files/assets/$A 2>&1 | grep -E "LOD|Error|error:"; $L $PY $K/home/lods.py $PRE bk /mnt/project-files/assets/$A $D/config.json 2>&1 | grep -E "^LOD|Error"; du -sh /mnt/project-files/assets/$A/;;
esac
