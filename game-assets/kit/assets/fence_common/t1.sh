#!/bin/bash
# t1.sh <asset> <bake size> <width> <spp> views... : test loop: bake, textures, test renders joined in ~/out/<asset>/s.png
export PATH=~/work/venv/bin:$PATH; A=$1; [ $2 = 0 ] || ~/kit/assets/fence_common/b.sh $A $2 | tail -8; ~/kit/assets/street_set2/t2.sh $A; W=$3; S=$4; shift 4; ~/kit/assets/street_set2/s2.sh $A $W $S "$@"
