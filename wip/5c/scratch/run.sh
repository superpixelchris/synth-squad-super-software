#!/bin/bash
# run.sh script.js ['{"json":"args"}'] : runs lib.js + script in the test build (HTML env to override)
S=/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5
( cat $S/lib.js; echo "const ARGS = ${2:-{\}};"; cat $S/$1 ) > $S/_run_$$.js
cd /tmp/claude-0/sp/lg && node run.js $S/_run_$$.js; rm -f $S/_run_$$.js
