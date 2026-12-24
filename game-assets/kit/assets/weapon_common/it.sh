#!/bin/bash
# it.sh asset : model + bake 1024 + tex, quiet
A=$1; cd ~/kit/assets/$A && ~/work/venv/bin/python gen.py && ~/kit/run.sh $A model | grep -E "ERR.*err|rror" ; [ -z "$NOBAKE" ] && ~/kit/run.sh $A bake ${2:-1024} | grep -E "rror|uv_fill|splits"; ~/kit/run.sh $A tex 2>&1 | grep -E "rror|line|done|hit"
