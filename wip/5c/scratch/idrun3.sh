#!/bin/bash
# idrun3.sh TAG HTML : the identity set (7 cast x 2 heights x 2 bodies x 6 poses x 4 views; 80 seeded looks) with every picture drawn from empty caches.
# (Without that some back views come out in one of two states depending on what was drawn before: a cache in the tool, as in 5b; see AGENT_BRIEF traps.)
S=/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5; TAG=$1; HTMLF=$2; cd /tmp/claude-0/sp/lg; mkdir -p $S/id3
for f in v5b_cast_new v5b_rnd_new_0 v5b_rnd_new_20 v5b_rnd_new_40 v5b_rnd_new_60; do
  sed "s#scratchpad/w/r#scratchpad/c5/id3#; s/TAG = 'new'/TAG = '$TAG'/; s/const shot = (name, pn, v) => { const c = /const CL = () => { for (const m of [shadeCache, cache, viewMemo, headMatchMemo, hatMaskCache, hatBaseCache, maskMemo, ruleCache, pixMemo, taperMemo, speckMemo, heightCache]) m.clear(); };\nconst shot = (name, pn, v) => { CL(); const c = /" $f.js > $S/_id_${TAG}_$f.js
  grep -q "CL(); const c" $S/_id_${TAG}_$f.js || echo "NOT PATCHED $f"
  ( HTML=file://$HTMLF node run.js $S/_id_${TAG}_$f.js > $S/id3/log_${TAG}_$f.txt 2>&1 ) &
done; wait; echo done $TAG
