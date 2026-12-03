const L = {
 tee: { top: 'Tee', slv: { len: 'short' }, low: ['trousers', {}] },
 long: { top: 'Plain', slv: { len: 'long', end: 'cuff' }, tc: '#3e9e76', low: ['trousers', { fit: 'slim', pocket: 'jeans' }] },
 tank: { top: 'Camisole', slv: { len: 'none' }, tc: '#f2c14e', low: ['shorts', { len: 'shorts' }], lc: '#5c687a' },
 hood: { top: 'Hoodie', slv: { len: 'long', fit: 'baggy', end: 'rib' }, tc: '#7a4fd0', low: ['trousers', { hem: 'joggers', fit: 'slim' }], lc: '#44474f' },
 shirt: { top: 'Casual shirt', slv: { len: 'long', end: 'shirt' }, tc: '#8fc1e3', low: ['trousers', { fit: 'tailored', waist: 'belt' }], lc: '#3b3f52' },
 polo: { top: 'Pocket', slv: { len: 'short' }, tc: '#2f8f83', low: ['shorts', { len: 'knee', pocket: 'cargo' }], lc: '#b89b6a' },
 stripe: { top: 'Tee', slv: { len: 'elbow', print: 'stripes' }, tc: '#e86a3f', low: ['skirt', 'Mini'], lc: '#284bbb' },
 dress: { top: 'Scoop', slv: { len: 'short' }, tc: '#d8508c', low: ['dress', 'Sophia dress'], lc: '#d8508c' },
 skirtl: { top: 'Knit', slv: { len: '34' }, tc: '#c7a13f', low: ['skirt', 'Maxi'], lc: '#6b4fa0' },
 skirtm: { top: 'Mockneck', slv: { len: 'long' }, tc: '#f0ede4', low: ['skirt', 'Midi'], lc: '#b43b3b' },
 wide: { top: 'Athletic', slv: { len: 'none' }, tc: '#3f7fe0', low: ['trousers', { fit: 'wide', hem: 'turnup' }], lc: '#2c2f3a' },
 work: { top: 'Shed shirt', slv: { len: 'elbow', end: 'roll' }, tc: '#7c8a5a', low: ['trousers', { pocket: 'cargo', detail: 'plaid' }], lc: '#6a5a44' },
 fit: { top: 'Short sleeve', slv: { len: 'short' }, tc: '#f08fb0', low: ['shorts', { len: 'shorts', hem: 'turnup', pocket: 'jeans' }], lc: '#3f6fb0' },
 pull: { top: 'Pullover', slv: { len: 'long', end: 'rib' }, tc: '#9c3f3f', low: ['trousers', { len: '34' }], lc: '#58606e' },
};
const names = (ARGS && ARGS.names) || Object.keys(L);
for (const n of names) for (const size of ARGS.sizes || ['child', 'small']) for (const body of ARGS.bodies || ['regular']) { LOOK({ ...L[n], size, body, hair: 'Bob', shoe: 'Sneakers' }); await wait(20);
  for (const v of ARGS.views || ['f', 'q', 'b']) SHOT('rv_' + n + '_' + size + '_' + body + '_' + v, v); }
return { imgs, errs, info };
