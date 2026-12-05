// ARGS: a list of {who:'Roddy'|seed, o:{rig2,body,height}, view, pose, box:[x0,y0,x1,y1]}: prints the owner of every pixel in each box
let txt = '';
for (const A of ARGS) { await HH.who(A.who, A.o); txt += JSON.stringify(A) + '\n' + HH.dump(A.view, A.pose || null, A.box) + '\n'; }
return txt + (HH.errs.length ? 'ERRS ' + HH.errs.join(';') : '');
