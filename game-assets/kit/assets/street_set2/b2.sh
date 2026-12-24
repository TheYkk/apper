#!/bin/bash
# b2.sh <asset> [size] [outsub] : bake with prep3.py; 4096 bakes go to ~/out/<asset>/fin and keep the 1024 UVs
A=$1; S=${2:-1024}; O=~/out/$A; PY=~/work/venv/bin/python; C=~/kit/assets/$A/config.json; H=~/kit/assets/street_set2
if [ $S = 4096 ]; then mkdir -p $O/fin; cd $O/fin; export REUSE=../bk; else cd $O; fi
$PY $H/prep3.py $O/base.glb bk $C $S 2>&1 | grep -E "tris'|overlap splits|cut |culled|Error|error"
