import json, base64
t=open('template.html').read()
sheets={k:'data:image/png;base64,'+base64.b64encode(open(k+'.png','rb').read()).decode() for k in ['skin','hair','mouths','tops','bottoms','accessories']}
cat=json.load(open('catalog.json'))
for v in cat.values():
    for a in v: a['r']=[int(x) for x in a['r']]; a['o']=[int(x) for x in a['o']]
t=t.replace('__SHEETS__',json.dumps(sheets)).replace('__CATALOG__',json.dumps(cat,separators=(',',':'))).replace('__DEFAULTS__',json.dumps(json.load(open('defaults.json')),separators=(',',':')))
open('dist/Synth Squad Rig Tool (old v1 builder).html','w').write(t)
print(len(t))
