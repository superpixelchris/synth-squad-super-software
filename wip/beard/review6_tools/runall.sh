#!/bin/bash
# bash runall.sh MAIN.html BRANCH.html OUTDIR "PARTS"   (renders every part of rv6.js on both builds, 4 at a time)
M=$1; B=$2; O=$3; PARTS=$4; D=$(cd "$(dirname "$0")" && pwd)
for p in $PARTS; do for w in main br; do H=$M; [ $w = br ] && H=$B; echo "$H $O/$w $p"; done; done | xargs -P 4 -n 3 sh -c 'node '"$D"'/drv.js "$0" "$1" "$2" '"$D/rv6.js"' 2>&1 | sed "s|^|$1 |"'
