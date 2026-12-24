#!/bin/bash
# final.sh <asset> : 4096 bake + textures + masks in its own work folder (~/out/<asset>/fin), so 1024 tests can go on
A=$1; O=~/out/$A/fin; mkdir -p $O; cd $O; cp ../base.glb .; D=~/kit/assets/$A; PY=~/work/venv/bin/python
[ -z "$SKIPBAKE" ] && { REUSE=../bk $PY ../../../kit/assets/street_common/prep2.py base.glb bk $D/config.json 4096 2>&1 | grep -E "texel|Error|error"; }
python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'],sep='\n')" | xargs -P ${P:-2} -I{} sh -c "$PY $D/texture.py bk tex {} --masks 2>&1 | tail -4"; echo FINAL DONE
