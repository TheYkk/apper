#!/bin/bash
# pub.sh asset name0 name1 ... : copy h_i.png renders and the asset sources to the project folder
A=$1; shift; D=/mnt/project-files/assets/$A/renders; mkdir -p $D /mnt/project-files/kit/assets/$A; i=0; for n in "$@"; do [ -f ~/out/$A/h_$i.png ] && cp ~/out/$A/h_$i.png $D/$n.png; i=$((i+1)); done
cp ~/kit/assets/$A/{gen.py,$A.sculta,config.json,texture.py} ~/kit/{sg.py,wtex.py,wrender.py} /mnt/project-files/kit/assets/$A/; ls $D
