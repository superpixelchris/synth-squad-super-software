"""Minimal PSB/PSD layer reader (raw + RLE channels). Usage: read(path) -> (W, H, [layers])"""
import struct, numpy as np
def packbits(data, n):
    out = bytearray(); i = 0
    while len(out) < n and i < len(data):
        c = data[i]; i += 1
        if c < 128: out += data[i:i + c + 1]; i += c + 1
        elif c > 128: out += bytes([data[i]]) * (257 - c); i += 1
    return bytes(out[:n])
def read(path):
    b = open(path, 'rb').read(); p = 0
    def u(fmt):
        nonlocal p; v = struct.unpack_from('>' + fmt, b, p); p += struct.calcsize('>' + fmt); return v if len(v) > 1 else v[0]
    assert b[:4] == b'8BPS'; p = 4; ver = u('H'); big = ver == 2; p += 6
    ch, H, W, depth, mode = u('HIIHH')
    L = lambda: u('Q') if big else u('I')
    n = u('I'); p += n                     # colour mode data
    n = u('I'); p += n                     # image resources
    lmlen = L(); lm_end = p + lmlen
    lilen = L(); count = u('h'); count = abs(count)
    layers = []
    for _ in range(count):
        t, l, bt, r = u('iiii'); nch = u('H'); chans = []
        for _ in range(nch): cid = u('h'); clen = L(); chans.append((cid, clen))
        sig = b[p:p + 4]; p += 4; key = b[p:p + 4]; p += 4
        op, clip, flags, _f = u('BBBB'); exlen = u('I'); ex_end = p + exlen
        ml = u('I'); p += ml; br = u('I'); p += br
        nl = b[p]; name = b[p + 1:p + 1 + nl].decode('latin-1'); p += ((nl + 1 + 3) // 4) * 4
        # additional info: look for luni (unicode name) and lsct (section divider)
        kind = 0; uname = None
        while p < ex_end - 8:
            s = b[p:p + 4]; k = b[p + 4:p + 8]; p += 8
            if s not in (b'8BIM', b'8B64'): break
            long_keys = {b'LMsk', b'Lr16', b'Lr32', b'Layr', b'Mt16', b'Mt32', b'Mtrn', b'Alph', b'FMsk', b'lnk2', b'FEid', b'FXid', b'PxSD'}
            ln = u('Q') if (big and k in long_keys) else u('I')
            if k == b'lsct' or k == b'lsdk': kind = struct.unpack_from('>I', b, p)[0]
            if k == b'luni':
                cnt = struct.unpack_from('>I', b, p)[0]; uname = b[p + 4:p + 4 + cnt * 2].decode('utf-16-be')
            p += ln
            if ln % 2 and False: p += 1
        p = ex_end
        layers.append(dict(name=uname or name, rect=(t, l, bt, r), chans=chans, opacity=op, visible=not (flags & 2), kind=kind, clip=clip))
    for ly in layers:
        t, l, bt, r = ly['rect']; h, w = bt - t, r - l; img = {}
        for cid, clen in ly['chans']:
            start = p; comp = u('H')
            if cid == -2 or cid == -3:            # masks: skip
                p = start + clen; continue
            if h <= 0 or w <= 0: p = start + clen; continue
            if comp == 0: data = b[p:p + w * h]
            elif comp == 1:
                cnts = struct.unpack_from('>' + ('I' if big else 'H') * h, b, p); p += (4 if big else 2) * h
                rows = []; 
                for c in cnts: rows.append(packbits(b[p:p + c], w)); p += c
                data = b''.join(rows)
            else: raise Exception('zip compression not supported')
            img[cid] = np.frombuffer(data, np.uint8).reshape(h, w); p = start + clen
        if h > 0 and w > 0 and 0 in img:
            a = img.get(-1, np.full((h, w), 255, np.uint8))
            ly['img'] = np.dstack([img[0], img[1], img[2], a])
    return W, H, layers
