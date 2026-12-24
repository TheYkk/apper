#!/bin/bash
# final.sh <asset> : 4K bake, textures with masks, package. Views file: assets/<a>/views.txt (name view size)
A=$1; cd ~/kit; [ -n "$SKIP" ] || ./grun.sh $A bake 4096; if [ -n "$WAITTEX" ]; then until [ -f /tmp/ch/ptex ]; do sleep 5; done; else ./grun.sh $A tex --masks; fi
mkdir -p ~/out/$A/renders; while read n v w e; do [ -n "$n" ] || continue; env ${e:-X=1} ./grun.sh $A shot ${w:-1400} 40 "$v" </dev/null >/dev/null; mv ~/out/$A/r.png ~/out/$A/renders/$n.png; done < assets/$A/views.txt
./grun.sh $A package; D=/mnt/project-files/assets/$A; mkdir -p $D/renders; cp ~/out/$A/renders/*.png $D/renders/; echo FINAL_DONE
