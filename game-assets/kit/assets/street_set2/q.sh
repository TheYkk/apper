#!/bin/bash
# q.sh <args of fin.sh> : waits for its turn, so finals never overlap
exec flock ~/out/.q.lock ~/kit/assets/street_set2/fin.sh "$@"
