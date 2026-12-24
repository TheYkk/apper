cd /home/user/lm; L=$1; J=$2; shift 2
if [ $# -gt 0 ]; then printf '%s\n' "$@"; else cat names.txt; fi | NUMBA_NUM_THREADS=2 xargs -P $J -I{} sh -c "/home/user/venv/bin/python bake.py {} $L >> bake$L.log 2>> bake$L.err || echo FAIL {} >> bake$L.log"
echo DONE >> bake$L.log
