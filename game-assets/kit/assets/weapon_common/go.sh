#!/bin/bash
# go.sh asset ["hero" v1 v2 ...] : gen, model, 1K bake, textures (sets in parallel), contact sheet. NOBAKE=1 skips model and bake
A=$1; shift; D=~/kit/assets/$A; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); cd ~/out/$A || exit 1
if [ -z "$NOBAKE" ]; then (cd $D && $PY gen.py) || exit 1; ~/kit/run.sh $A model | grep -iE "err"; python3 ~/kit/tris.py $A; $PY ~/kit/prep.py base.glb bk $D/config.json ${SZ:-1024} 2>&1 | grep -E "rror|uv_fill|overlap spl"; fi
for s in $(python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'])"); do $PY $D/texture.py bk tex $s 2>&1 | grep -vE "^base|^done" & done; wait
[ $# -gt 0 ] && ~/kit/sheet.sh $A "$@"; ls -la ~/out/$A/s.jpg
