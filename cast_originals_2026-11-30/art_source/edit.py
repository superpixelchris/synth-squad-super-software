"""Replace rows of a piece (bbox coordinates as shown by show.py): python3 art/edit.py cat:i 'r:ROW' ... (r = row index in the bbox)"""
import sys
sys.path.insert(0, 'art'); from show import grid
def setrows(cat, i, rows):
    path = f'art/src/{cat}_{i}.txt'; lines = open(path).read().splitlines()
    head = [l for l in lines if l.startswith('# ') or (len(l) > 1 and l[1] == '=' and ',' in l)]; body = [l for l in lines if l not in head]
    pal, g, x0, y0 = grid(cat, int(i))
    for k, row in rows.items():
        b = body[y0 + k]; body[y0 + k] = b[:x0] + row + b[x0 + len(row):]
    open(path, 'w').write('\n'.join(head + body) + '\n')
if __name__ == '__main__':
    cat, i = sys.argv[1].split(':'); rows = {}
    for a in sys.argv[2:]: k, v = a.split(':', 1); rows[int(k)] = v
    setrows(cat, int(i), rows)
def setcell(cat, i, rows, x0, y0, clear=True):
    """Write rows at absolute cell coordinates (x0, y0); clear=True empties the cell first."""
    path = f'art/src/{cat}_{i}.txt'; lines = open(path).read().splitlines()
    head = [l for l in lines if l.startswith('# ') or (len(l) > 1 and l[1] == '=' and ',' in l)]; body = [l for l in lines if l not in head]
    if clear: body = ['.' * len(b) for b in body]
    for k, row in enumerate(rows):
        b = body[y0 + k]; body[y0 + k] = b[:x0] + row + b[x0 + len(row):]
    open(path, 'w').write('\n'.join(head + body) + '\n')
