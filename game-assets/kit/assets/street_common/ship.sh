#!/bin/bash
# ship.sh <asset> "name:view" ... : hero renders from the 4K maps, then package to the project folder
A=$1; shift; K=~/kit; PY=~/work/venv/bin/python; PRE=$(python3 -c "print(''.join(w.capitalize() for w in '$A'.split('_')))"); D=/mnt/project-files/assets/$A; cd ~/out/$A/fin; mkdir -p rend $D/renders; rm -f h_*.png rend/*
V=(); N=(); for x in "$@"; do N+=("${x%%:*}"); V+=("${x#*:}"); done
$PY $K/render.py bk/prep.blend tex $PRE h.png ${W:-1400} ${SPP:-20} "${V[@]}" 2>&1 | grep -E "Error|error:"
for i in "${!N[@]}"; do cp h_$i.png rend/${N[$i]}.png; done
[ -n "$NOPACK" ] || { $PY $K/package.py $A $PRE bk tex $D 2>&1 | grep -E "LOD|Error|error:"; $PY $K/lods.py $PRE bk $D 2>&1 | grep -E "^LOD|Error"; cp rend/*.png $D/renders/; mkdir -p /mnt/project-files/kit/assets/$A; cp -r $K/assets/$A/. /mnt/project-files/kit/assets/$A/; }
echo SHIPPED $A
