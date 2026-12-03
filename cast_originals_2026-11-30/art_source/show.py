import sys
def grid(cat,i):
    rows=open(f'art/src/{cat}_{i}.txt').read().splitlines()[1:]
    pal=[l for l in rows if len(l)>1 and l[1]=='=' and ',' in l]; g=[l for l in rows if l not in pal]
    ys=[y for y,l in enumerate(g) if l.strip('.')]
    if not ys: return pal,[],0,0
    xs=[x for l in g for x,c in enumerate(l) if c!='.']
    return pal,[g[y][min(xs):max(xs)+1] for y in range(min(ys),max(ys)+1)],min(xs),min(ys)
if __name__ == '__main__':
  cats=sys.argv[1].split(','); idx=[int(x) for x in sys.argv[2].split(',')]
  for i in idx:
      G=[grid(c,i) for c in cats]
      print(f'== {i}', '  '.join(f'{c}@{g[2]},{g[3]} {g[0]}' for c,g in zip(cats,G)))
      H=max(len(g[1]) for g in G); Wd=[max([len(r) for r in g[1]]+[0]) for g in G]
      for y in range(H): print('  '+'   '.join((g[1][y] if y<len(g[1]) else '').ljust(w) for g,w in zip(G,Wd)))
