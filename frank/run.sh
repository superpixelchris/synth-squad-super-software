# rebuild Frank's pieces from scratch: template without him -> measure -> cut -> add -> build
set -e
cd /home/claude/rig
cp /tmp/claude-0/sp/edits_pre_frank.json edits.json; echo '[]' > native_short.json
bash cleanup/rebuild.sh >/dev/null 2>&1
cp frank/meas_f.js /tmp/claude-0/sp/meas_f.js; (cd /tmp/claude-0/sp && node meas_f.js >/dev/null)
python3 frank/prep.py >/dev/null
python3 frank2/prep.py >/dev/null
python3 chars/build3.py >/dev/null
python3 frank/add_frank.py | tail -1
python3 bodies/apply_piece_fixes.py
python3 bodies/char_top_skin.py
python3 bodies/finish_tees.py
python3 bodies/register_trousers.py
python3 bodies/char_big_sleeves.py
python3 bodies/seam_bodies.py
python3 bodies/apply_pixel_keep.py
bash cleanup/rebuild.sh >/dev/null 2>&1
