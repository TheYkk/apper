#!/bin/bash
# check.sh <asset>: reopens the finished GLB, lists UV overlap and pivots, and counts package files
P=/mnt/project-files/assets/$1; PY=~/work/venv/bin/python; G=$(ls $P/*.glb); $PY ~/kit/uvaudit.py $G 2>&1 | grep -E "ov|OUTSIDE" | awk '{split($3,a,"%"); if (a[1]+0>0.8) print}' ; $PY ~/kit/assets/scifi_kit2/audit.py $G 2>&1 | grep -v INFO | tail -40; ls $P $P/renders; ls $P/textures | wc -l; ls $P/painter/layer_masks | wc -l
