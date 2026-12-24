#!/bin/bash
# g.sh <asset> size "az,el,dist,x,y,z"... : gen.py -> sculta -> triangle count -> clay close-ups in ~/out/<asset>/cl.png
A=$1; S=$2; shift 2; PY=~/work/venv/bin/python; $PY ~/kit/assets/$A/gen.py && ~/kit/run.sh $A model && $PY ~/kit/assets/road_common/tris.py $A
[ $# -gt 0 ] && $PY ~/kit/assets/street_set2/cl.py $A $S "$@" 2>&1 | grep -E "Error|error"; true
