#!/bin/bash
# go.sh asset views... : rebuild the model, then look
A=$1; shift; ~/kit/vehicles2/m.sh $A model 60 > ~/out/$A.log 2>&1; grep -iE "^(ERROR|error)|Traceback|Error:|line [0-9]+.*(error|undefined|unknown)" ~/out/$A.log | grep -v "^WARN" | cut -c1-400 | head -8; ~/kit/vehicles2/m.sh $A look "$@"
