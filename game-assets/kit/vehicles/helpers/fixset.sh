#!/bin/bash
# fixset.sh asset set view... : redo one 4K texture set, re-render named views, repackage
A=$1; S=$2; shift 2; cd ~/out/$A; flock ~/kit/.cpu.lock ~/work/venv/bin/python ~/kit/assets/$A/texture.py bk tex $S --masks | tail -1
for n in "$@"; do read _ v w <<<"$(grep "^$n " ~/kit/assets/$A/views.txt)"; ~/kit/${R:-vrun}.sh $A shot ${w:-1400} 40 "$v" </dev/null >/dev/null; mv r.png renders/$n.png; done
~/kit/${R:-vrun}.sh $A package; cp renders/*.png /mnt/project-files/assets/$A/renders/; echo FIX_DONE
