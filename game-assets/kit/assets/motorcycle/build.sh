#!/bin/bash
cd "$(dirname "$0")"; python3 gen.py && cat common.part body.part body2.part gen.part > motorcycle.sculta; rm -f ~/out/motorcycle/base.glb; ~/kit/vrun.sh motorcycle model
