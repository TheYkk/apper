#!/bin/bash
# final.sh <asset> "<hero view>" ["<close view>" ...] : 4K bake, 4K textures, package, renders into assets/<a>/renders (hero large, close-ups smaller)
A=$1; H=$2; shift 2; R=~/kit/glass/run.sh; O=~/out/$A; D=/mnt/project-files/assets/$A
[ -n "$SKIPBAKE" ] || $R $A bake 4096 | tail -1; [ -n "$ONLYSHOT" ] || { $R $A tex --masks; $R $A package; }
mkdir -p $D/renders; $R $A shot ${W:-1300} ${SPP:-24} "$H"; cp $O/r.png $D/renders/hero.png; echo HERO_DONE $A
[ $# -gt 0 ] && { ASP=.75 $R $A shot 1100 20 "$@"; i=1; for f in $(ls $O/r.png $O/r_*.png 2>/dev/null | sort -V); do cp $f $D/renders/close_$i.png; i=$((i+1)); done; }; echo FINAL_DONE $A
