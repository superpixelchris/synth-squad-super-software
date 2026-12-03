"""Set the left part of rows: python3 art/lefts.py cat:i 'r:PREFIX' ... (keeps the rest of the row)"""
import sys
sys.path.insert(0, 'art'); from show import grid; from edit import setrows
cat, i = sys.argv[1].split(':'); pal, g, x0, y0 = grid(cat, int(i)); rows = {}
for a in sys.argv[2:]:
    k, v = a.split(':', 1); k = int(k); rows[k] = v + g[k][len(v):]
setrows(cat, int(i), rows)
