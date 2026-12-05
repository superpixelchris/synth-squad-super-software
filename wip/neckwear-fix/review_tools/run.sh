#!/bin/bash
# bash rvt/run.sh <build: main|branch|main2> <suite> <total cases> [procs]
R=/tmp/claude-0/-home-user-synth-squad-super-software/eaf9a1d9-0e30-5d59-b999-26ab14ee101d/scratchpad/rv
B=$1; S=$2; T=$3; P=${4:-4}; HTML=$R/${B%2}.html; C=$(( (T + P - 1) / P ))
D=$(dirname "$0")
for i in $(seq 0 $((P-1))); do node $D/drv.js $HTML $R/$B/$S $S $((i*C)) $(((i+1)*C)) & done; wait
