#!/bin/bash
# pbake.sh <asset> [size] : like run.sh bake, with prep2.py (extra UV cuts)
mkdir -p ~/out/$1; cd ~/out/$1; ~/work/venv/bin/python ~/kit/assets/street_common/prep2.py base.glb bk ~/kit/assets/$1/config.json ${2:-1024} 2>&1 | grep -E "^\[.*(tris|texel|pass|redone)|Error|error"
