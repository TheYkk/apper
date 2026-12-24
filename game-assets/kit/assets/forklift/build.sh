#!/bin/bash
cd "$(dirname "$0")"; cat common.part wheel.part body.part body2.part body3.part > forklift.sculta; rm -f base.glb; ~/kit/vrun.sh forklift model
