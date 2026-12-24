#!/bin/bash
# post.sh asset log : wait for REFINAL, then overlap check and final renders
A=$1; until grep -q REFINAL $2; do sleep 3; done
cd ~/kit; ~/work/venv/bin/python uvcheck.py $A 2>&1 | grep overlap | cut -c1-200
exec 9>~/kit/.render.lock; flock 9; r(){ flock -u 9; flock 9; bash ./ws.sh "$@"; }
case $A in
crossbow) STAND=1 OUT=h r $A 1500 24 -25,50,3.05,0,0,.07 -32,32,1.15,-.01,0,.09;;
pump_shotgun) ASP=.5 OUT=h r $A 1800 24 0,0,4.15,.148,0,.10; OUT=c r $A 1400 28 -20,20,1.02,.07,0,.13; BACK=1 OUT=d r $A 1400 28 165,22,1.15,.09,0,.13; mv ~/out/$A/c_0.png ~/out/$A/h_1.png; mv ~/out/$A/d_0.png ~/out/$A/h_2.png;;
war_hammer) ASP=.52 OUT=h r $A 1700 20 0,0,4.4,-.022,0,-.02; OUT=c r $A 1300 24 -28,24,1.08,.33,0,.025 -30,25,.95,-.30,0,-.01; mv ~/out/$A/c_0.png ~/out/$A/h_1.png; mv ~/out/$A/c_1.png ~/out/$A/h_2.png;;
katana) ASP=.52 OUT=h r $A 1700 24 0,0,4.1,.2275,0,-.045; OUT=c r $A 1300 28 -30,22,.8,-.04,0,-.01 -22,18,.62,-.235,0,-.005 0,20,1.0,.19,0,-.11; for i in 0 1 2; do mv ~/out/$A/c_$i.png ~/out/$A/h_$((i+1)).png; done;;
esac
echo POSTED $A $(date +%T)
