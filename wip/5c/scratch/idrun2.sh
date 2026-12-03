#!/bin/bash
# idrun2.sh TAG HTML : as idrun.sh, with the live sway spring (hair and cloth swinging after a pose change, timed by the clock: the source of the back-of-head noise) held still
S=/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5; TAG=$1; HTMLF=$2; cd /tmp/claude-0/sp/lg
for f in v5b_cast_new v5b_rnd_new_0 v5b_rnd_new_20 v5b_rnd_new_40 v5b_rnd_new_60; do
  ( echo "window.liveSway = liveSway = () => Object.fromEntries(Object.keys(SWAY).map(k => [k, 0]));"; sed "s#scratchpad/w/r#scratchpad/c5/id2#; s/TAG = 'new'/TAG = '$TAG'/" $f.js ) > $S/_id_${TAG}_$f.js
  ( HTML=file://$HTMLF node run.js $S/_id_${TAG}_$f.js > $S/id2/log_${TAG}_$f.txt 2>&1 ) &
done; wait; echo done $TAG
