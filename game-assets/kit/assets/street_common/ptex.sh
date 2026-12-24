#!/bin/bash
# ptex.sh <asset> [--masks] : texture every set, two at a time
A=$1; O=~/out/$A; cd $O; D=~/kit/assets/$A
python3 -c "import json;print(*json.load(open('$D/config.json'))['sets'],sep='\n')" | xargs -P ${P:-2} -I{} sh -c "~/work/venv/bin/python $D/texture.py bk tex {} $2 2>&1 | tail -12"
