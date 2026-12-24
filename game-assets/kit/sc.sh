#!/bin/bash
# usage: sc.sh file.sculta outdir   -> base.glb + base.png
mkdir -p "$2"; ~/src/sculta/target/release/sculta eval --no-strict --scene --out "$2/base.glb" --render "$2/base.png" "$1" 2>&1 | grep -iE "ERR|WARN|NM=[1-9]|WT=[^o]|approx" | head -${3:-30}; ls -la "$2" | grep base
