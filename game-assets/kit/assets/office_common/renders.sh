#!/bin/bash
# renders.sh <asset> [W] [SAMPLES] "hero view" "close view"... : final pictures into the package (hero.png, close_1.png ...)
A=$1; W=$2; S=$3; shift 3; O=~/out/$A; D=/mnt/project-files/assets/$A/renders; mkdir -p $D
~/kit/assets/office_common/run.sh $A shot $W $S "$@"
[ -f $O/r.png ] && cp $O/r.png $D/hero.png
for f in $O/r_*.png; do n=$(basename $f .png); n=${n#r_}; [ $n = 0 ] && cp $f $D/hero.png || cp $f $D/close_$n.png; done
ls $D
