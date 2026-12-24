#!/bin/bash
# final.sh <asset> : 4K bake, textures with masks, package. Views file: assets/<a>/views.txt (name view size)
A=$1; cd ~/kit; [ -n "$SKIP" ] || ./vrun.sh $A bake 4096; ./vrun.sh $A tex --masks
mkdir -p ~/out/$A/renders; while read n v w; do [ -n "$n" ] || continue; ./vrun.sh $A shot ${w:-1400} 40 "$v" </dev/null >/dev/null; mv ~/out/$A/r.png ~/out/$A/renders/$n.png; done < assets/$A/views.txt
./vrun.sh $A package; D=/mnt/project-files/assets/$A; mkdir -p $D/renders; cp ~/out/$A/renders/*.png $D/renders/; echo FINAL_DONE
