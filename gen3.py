import os
import json, base64
t=open('template3.html').read()
L=json.load(open('layout2.json'))
sheets={k:'data:image/png;base64,'+base64.b64encode(open(f'out/{k}.png','rb').read()).decode() for k in L['layout']}
c=lambda o: json.dumps(o,separators=(',',':'))
t=t.replace('__SHEETS__',json.dumps(sheets)).replace('__LAYOUT__',c(L['layout'])).replace('__DEFAULTS__',c(L['defaults'])).replace('__MIGRATE__',c(L['migrate'])).replace('__SHORTS__',c(L.get('shorts',[1,6,8])))
import time
t=t.replace('__BUILD__',time.strftime('%Y%m%d-%H%M%S')).replace('__BAKED_UNTIL__',str(json.load(open('baked_until.json')) if os.path.exists('baked_until.json') else 0)).replace('__ABSORBED__',json.dumps(L.get('absorbed',[]))).replace('__SHEETS_BAKED__',json.dumps(json.load(open('sheets_baked.json')))).replace('__PIVOTS__',json.dumps(json.load(open('pivots.json')))).replace('__SIDES__',json.dumps(json.load(open('sides.json')))).replace('__LONGHAIR__',json.dumps(L.get('longhair',[]))).replace('__NATIVE_SHORT__',open('native_short.json').read() if os.path.exists('native_short.json') else '[]').replace('__SKELETON_AT__',open('skeleton_at.json').read()).replace('__ANIMS__',open('anims.json').read()).replace('__POSES__',open('poses.json').read()).replace('__EXPRESSIONS__',open('expressions.json').read()).replace('__PROPCELL0__',json.dumps([L['groupmin']['prop'][0]-L['margin'],L['groupmin']['prop'][1]-L['margin']]))
import gzip
_ft=''.join(f'<script type="application/x-gzip-base64" id="{i}">'+base64.b64encode(gzip.compress(open('facetrack/'+f,'rb').read(),9)).decode()+'</script>\n' for i,f in [('ft_bundle','vision_bundle.mjs'),('ft_loader','vision_wasm_internal.js'),('ft_wasm','vision_wasm_internal.wasm'),('ft_model','face_landmarker.task')])
t=t.replace('__FACETRACK__','<!-- MediaPipe Face Landmarker 0.10.20 (Apache 2.0), for webcam face capture -->\n'+_ft)
t=t.replace('__PROPDB__','<!-- the built-in prop database (objects from the Synth Squad Crocotile sets) -->\n<script type="application/x-gzip-base64" id="prop_db">'+base64.b64encode(gzip.compress(open('propdb.json','rb').read(),9)).decode()+'</script>\n' if os.path.exists('propdb.json') else '')
t=t.replace('</script>\n__SETSHEET__','</script>\n')
t=t.replace('__PROPDB__','')
t=t.replace('<!-- modular tops -->', ('<script type="application/x-png-base64" id="tops_modular">'+base64.b64encode(open('tops_modular.png','rb').read()).decode()+'</script>\n<script type="application/json" id="tops_modular_json">'+open('tops_modular.json').read()+'</script>') if os.path.exists('tops_modular.png') else '')
t=t.replace('<!-- set sheet -->', ('<script type="application/x-png-base64" id="set_sheet">'+base64.b64encode(open('setsheet.png','rb').read()).decode()+'</script>') if os.path.exists('setsheet.png') else '')
t=t.replace('<!-- builtin sets -->', ('<script type="application/x-gzip-base64" id="builtin_sets">'+base64.b64encode(gzip.compress(open('builtin_sets.json','rb').read(),9)).decode()+'</script>') if os.path.exists('builtin_sets.json') else '')
t=t.replace('__STYLEGUIDE__','data:image/png;base64,'+base64.b64encode(open('out/styleguide.png','rb').read()).decode())
# Where the built tool is written is the caller's choice, never a default: a quick build (cleanup/rebuild.sh) passes a
# scratch file and only release.py passes the delivered file, so a quick build can never overwrite what the user holds.
import sys
if len(sys.argv) != 2: sys.exit('usage: python3 gen3.py <output html>  (quick builds: cleanup/rebuild.sh; the delivered file: release.py)')
open(sys.argv[1],'w').write(t); print(len(t))
