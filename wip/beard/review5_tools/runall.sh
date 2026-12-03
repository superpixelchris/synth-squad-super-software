#!/bin/bash
# bash runall.sh MAIN.html BRANCH.html OUTDIR SCRIPT "PARTS"   (renders every part on both builds, 6 at a time)
M=$1; B=$2; O=$3; SC=$4; PARTS=$5; D=$(cd "$(dirname "$0")" && pwd)
jobs_=()
for p in $PARTS; do for w in main br; do H=$M; [ $w = br ] && H=$B; echo "$H $O/$w $p"; done; done | xargs -P 6 -n 3 sh -c 'node '"$D"'/drv.js "$0" "$1" "$2" '"$D/$SC"' 2>&1 | sed "s|^|$1 |"'
