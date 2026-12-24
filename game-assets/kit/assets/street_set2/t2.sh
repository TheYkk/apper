#!/bin/bash
# t2.sh <asset> [--masks] : textures, in ~/out/<asset> or in fin/ with FIN=1
A=$1; cd ~/out/$A; [ -n "$FIN" ] && cd fin; D=~/kit/assets/$A
python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'],sep='\n')" | grep -E "${SETS:-.}" | xargs -P ${P:-3} -I{} sh -c "~/work/venv/bin/python $D/texture.py bk tex {} $2 2>&1 | grep -vE '^[a-z]+ (art|done) ' | tail -8"
