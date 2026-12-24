#!/bin/bash
# finish.sh <asset> <stages: b=bake t=tex r=render p=package> "<name:view>" ...   log in ~/out/<asset>/finish.log
A=$1; S=$2; shift 2; R=~/kit/assets/scifi_kit2/run.sh; cd ~/out/$A; N=(); V=(); for q in "$@"; do N+=("${q%%:*}"); V+=("${q#*:}"); done
{ [[ $S == *b* ]] && $R $A bake 4096; date; [[ $S == *t* ]] && $R $A tex --masks; date; D=/mnt/project-files/assets/$A
if [[ $S == *r* ]]; then $R $A shot 1500 28 "${V[@]}"; mkdir -p $D/renders; for i in "${!N[@]}"; do cp r_$i.png $D/renders/${N[$i]}.png; done; fi; date
[[ $S == *p* ]] && $R $A package; date; echo ALLDONE; } > finish.log 2>&1
