#!/bin/bash
# run.sh <asset> <stage> ...   stages: gen | model | clay | bake SIZE | tex [--masks] | shot W SPP "view"... | package
# shared prep/lods from the main kit, own package.py (more than 64 materials) and render.py (ASP, KEY, ENV, GLOW, FIT)
set -o pipefail; A=$1; ST=$2; K=~/kit; D=$K/assets/$A; C=$K/assets/office_common; O=~/out/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); mkdir -p $O; cd $O
F='INFO|Fra:|^$|Deprec|use_nodes|^Info|Saved|Time|bpy\.'
case $ST in
 model) $PY $D/gen.py && $K/sc.sh $D/$A.sculta $O 400 | grep -E "ERR|WARN|error|line" | cut -c1-900; ls -la $O/base.glb | cut -c20-80;;
 clay) $PY $K/preview.py base.glb clay.png ${3:-800} 2>&1 | grep -E "objects|Error|error" | cut -c1-300;;
 bake) $PY $C/prep.py base.glb bk $D/config.json ${3:-1024} 2>&1 | grep -vE "$F";;
 tex) [ -n "$PAR" ] || PAR=$([ "$(python3 -c "import json;print(json.load(open('bk/info.json'))['size'])")" -gt 2048 ] && echo 2 || echo 4)
   python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'],sep='\n')" | grep -E "${SETS:-.}" | xargs -P $PAR -I{} sh -c "$PY $D/texture.py bk tex {} $3 > tex_{}.log 2>&1; echo \"[{}] \$(tail -n 4 tex_{}.log | tr '\n' ' ')\"";;
 shot) W=$3; SPP=$4; shift 4; rm -f r.png r_*.png; $PY $C/render.py bk/prep.blend tex $PRE r.png $W $SPP "$@" 2>&1 | grep -E "Error|error:"; ls $O/r*.png;;
 package) $PY $C/package.py $A $PRE bk tex /mnt/project-files/assets/$A 2>&1 | grep -E "LOD|Error|error:"; $PY $K/lods.py $PRE bk /mnt/project-files/assets/$A 2>&1 | grep -E "^LOD|Error"; du -sh /mnt/project-files/assets/$A/;;
esac
