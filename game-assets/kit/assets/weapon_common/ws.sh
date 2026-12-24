#!/bin/bash
# ws.sh asset W spp view... -> ~/out/asset/w_i.png
A=$1; W=$2; S=$3; shift 3; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); cd ~/out/$A; ~/work/venv/bin/python ~/kit/wrender.py bk/prep.blend tex $PRE ${OUT:-w}.png $W $S "$@" 2>&1 | grep -E "Error|error:"; true
