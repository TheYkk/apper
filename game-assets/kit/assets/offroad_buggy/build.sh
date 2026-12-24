#!/bin/bash
A=$(basename "$(cd "$(dirname "$0")"; pwd)"); cd "$(dirname "$0")"; [ -f gen.py ] && python3 gen.py; cat common.part $(ls body*.part gen.part 2>/dev/null) > $A.sculta; rm -f ~/out/$A/base.glb; ~/kit/vrun.sh $A model
