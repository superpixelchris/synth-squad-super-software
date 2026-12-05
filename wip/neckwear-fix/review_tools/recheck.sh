#!/bin/bash
# re-render only the differing cases, 3 times per build, each suite in its own process
R=/tmp/claude-0/-home-user-synth-squad-super-software/eaf9a1d9-0e30-5d59-b999-26ab14ee101d/scratchpad/rv; D=$(dirname "$0")
for k in 1 2 3; do for b in main branch; do
  for s in cast rand posed castnw nw; do ONLY=$R/only_$s.json node $D/drv.js $R/$b.html $R/rc/$b$k/$s $s & done; wait
done; done
