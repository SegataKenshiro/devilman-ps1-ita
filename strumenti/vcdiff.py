"""(Copiato da Linda Cube, strumenti/vcdiff.py, 8 dic 2026.) Applicatore VCDIFF (RFC 3284, il formato di xdelta3) — senza compressione secondaria.

Uso: python3 -I vcdiff.py <sorgente> <patch.xdelta> <uscita> [--elenco <file_zone.txt>]
Con --elenco scrive anche, per ogni finestra, quali parti dell'uscita sono COPIATE dalla sorgente
alla stessa posizione (= invariate) e quali sono AGGIUNTE/spostate (= cambiate).
"""
import sys
import zlib


def leggi_int(b, p):
    v = 0
    while True:
        c = b[p]
        p += 1
        v = (v << 7) | (c & 0x7F)
        if not c & 0x80:
            return v, p


def tabella_codici():
    # Tabella predefinita RFC 3284 §5.6: (tipo1, dim1, modo1, tipo2, dim2, modo2); tipi 0=NOOP 1=ADD 2=RUN 3=COPY
    t = [(2, 0, 0, 0, 0, 0)]
    for s in [0] + list(range(1, 18)):
        t.append((1, s, 0, 0, 0, 0))
    for m in range(9):
        t.append((3, 0, m, 0, 0, 0))
        for s in range(4, 19):
            t.append((3, s, m, 0, 0, 0))
    for m in range(6):
        for a in range(1, 5):
            for c in range(4, 7):
                t.append((1, a, 0, 3, c, m))
    for m in range(6, 9):
        for a in range(1, 5):
            t.append((1, a, 0, 3, 4, m))
    for m in range(9):
        t.append((3, 4, m, 1, 1, 0))
    assert len(t) == 256, len(t)
    return t


def applica(src, patch, zone=None):
    T = tabella_codici()
    assert patch[:3] == b'\xd6\xc3\xc4', 'non è VCDIFF'
    hi = patch[4]
    p = 5
    if hi & 1:
        raise SystemExit('compressione secondaria non supportata')
    if hi & 2:
        raise SystemExit('tabella codici personalizzata non supportata')
    if hi & 4:
        n, p = leggi_int(patch, p)
        p += n  # intestazione applicazione (nomi dei file)
    out = bytearray()
    S_NEAR, S_SAME = 4, 3
    while p < len(patch):
        wi = patch[p]
        p += 1
        seg = b''
        seg_pos = 0
        if wi & 3:
            seg_len, p = leggi_int(patch, p)
            seg_pos, p = leggi_int(patch, p)
            seg = src[seg_pos:seg_pos + seg_len] if wi & 1 else bytes(out[seg_pos:seg_pos + seg_len])
        _, p = leggi_int(patch, p)            # lunghezza codifica delta
        tlen, p = leggi_int(patch, p)
        di = patch[p]
        p += 1
        if di:
            raise SystemExit('compressione secondaria nella finestra non supportata')
        la, p = leggi_int(patch, p)
        li, p = leggi_int(patch, p)
        lc, p = leggi_int(patch, p)
        adler = None
        if wi & 4:
            adler = int.from_bytes(patch[p:p + 4], 'big')
            p += 4
        data = patch[p:p + la]; p += la
        inst = patch[p:p + li]; p += li
        addr = patch[p:p + lc]; p += lc
        dp = ip = ap = 0
        near = [0] * S_NEAR
        nslot = 0
        same = [0] * (S_SAME * 256)
        tgt = bytearray()
        start_out = len(out)

        def copia_ind(here, mode):
            nonlocal ap, nslot
            if mode == 0:
                a, ap = leggi_int(addr, ap)
            elif mode == 1:
                v, ap = leggi_int(addr, ap)
                a = here - v
            elif mode < 2 + S_NEAR:
                v, ap = leggi_int(addr, ap)
                a = near[mode - 2] + v
            else:
                m = mode - (2 + S_NEAR)
                a = same[m * 256 + addr[ap]]
                ap += 1
            near[nslot] = a
            nslot = (nslot + 1) % S_NEAR
            same[a % (S_SAME * 256)] = a
            return a

        while ip < len(inst):
            code = inst[ip]
            ip += 1
            for (ty, sz, md) in ((T[code][0], T[code][1], T[code][2]), (T[code][3], T[code][4], T[code][5])):
                if ty == 0:
                    continue
                if sz == 0:
                    sz, ip = leggi_int(inst, ip)
                if ty == 1:
                    tgt += data[dp:dp + sz]
                    if zone is not None:
                        zone.append(('ADD', start_out + len(tgt) - sz, sz))
                    dp += sz
                elif ty == 2:
                    tgt += bytes([data[dp]]) * sz
                    if zone is not None:
                        zone.append(('RUN', start_out + len(tgt) - sz, sz))
                    dp += 1
                else:
                    here = len(seg) + len(tgt)
                    a = copia_ind(here, md)
                    pos_out = start_out + len(tgt)
                    if a + sz <= len(seg):          # copia intera dalla sorgente: stessa cosa, piu' veloce
                        tgt += seg[a:a + sz]
                    else:
                      for k in range(sz):
                        q = a + k
                        tgt.append(seg[q] if q < len(seg) else tgt[q - len(seg)])
                    if zone is not None:
                        stesso = (wi & 1) and a < len(seg) and seg_pos + a == pos_out
                        zone.append(('COPIA=' if stesso else 'COPIA~', pos_out, sz))
        assert len(tgt) == tlen, (len(tgt), tlen)
        if adler is not None and zlib.adler32(bytes(tgt)) != adler:
            print(f'ATTENZIONE: checksum della finestra a {start_out:#x} non torna')
        out += tgt
    return bytes(out)


if __name__ == '__main__':
    import mmap
    src = mmap.mmap((fs := open(sys.argv[1], 'rb')).fileno(), 0, access=mmap.ACCESS_READ)
    patch = open(sys.argv[2], 'rb').read()
    zone = [] if '--elenco' in sys.argv else None
    out = applica(src, patch, zone)
    open(sys.argv[3], 'wb').write(out)
    print('scritti', len(out), 'byte')
    if zone is not None:
        f = sys.argv[sys.argv.index('--elenco') + 1]
        with open(f, 'w') as o:
            for t, a, n in zone:
                o.write(f'{t}\t{a}\t{n}\n')
