#!/bin/bash
# par.sh asset set... : texture previews, two at a time
A=$1; shift; cd ~/out/$A; printf '%s\n' "$@" | xargs -P2 -I{} sh -c "~/work/venv/bin/python ~/kit/assets/$A/texture.py bk tex {} 2>&1 | tail -4"
