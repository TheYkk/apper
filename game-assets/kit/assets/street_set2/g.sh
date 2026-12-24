#!/bin/bash
# g.sh <asset> : gen.py -> sculta -> clay sheet
A=$1; python3 ~/kit/assets/$A/gen.py && ~/kit/run.sh $A model && NOLOCK=1 ~/kit/run.sh $A clay ${2:-900}
