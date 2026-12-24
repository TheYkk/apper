#!/bin/bash
# b.sh <asset> [size] : UVs and bakes. 4096 goes to ~/out/<asset>/fin
A=$1; S=${2:-1024}; O=~/out/$A; [ $S = 4096 ] && O=$O/fin; mkdir -p $O; cd $O
~/work/venv/bin/python ~/kit/assets/fence_common/prep4.py ~/out/$A/base.glb bk ~/kit/assets/$A/config.json $S 2>&1 | grep -E "tris'|tris [0-9]|uv_fill|overlap splits|culled|REMOVED|Error|error"
