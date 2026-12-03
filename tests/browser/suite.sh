for t in scenetab_t sui_t natsel_t db_t role_t pack_t legacy_t bld_t bld2_t bld3_t paint_t surf_t cam_t wheel_t card_t shot_t spot_t rim_t pages_t dlg_t prop2_t conf_t sheet_t sun_t colpaint_t repro4_t preset_t fenceui_t tpl_t mod_t; do
  echo "=== $t"; timeout 400 node $t.js 2>&1 | grep -v "Canvas2D\|willReadFrequently" | tail -6
done
