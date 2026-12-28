#!/usr/bin/env python3
"""LZ di Devilman: u16 = numero di pezzi (byte singoli + copie), poi bandiere (bit alto per primo; 1 = copia).
Copia: u16 big endian, lunghezza (w>>10)+1, distanza (w&0x3ff)+1. Il blocco e' completato a zero fino al settore."""
def apri(d,p=0,massimo=1<<20):
    n=d[p]|d[p+1]<<8; i=p+2; o=bytearray(); b=k=0
    for _ in range(n):
        if not k: b=d[i]; i+=1; k=8
        k-=1
        if b>>k&1:
            w=d[i]<<8|d[i+1]; i+=2; q=(w&1023)+1; l=(w>>10)+1
            if q>len(o): raise ValueError('distanza oltre inizio')
            if q>=l: o+=o[-q:len(o)-q+l]
            else: s=bytes(o[-q:]); o+=(s*(l//q+1))[:l]
        else: o.append(d[i]); i+=1
        if len(o)>massimo: raise ValueError('troppo lungo')
    return bytes(o),i
def chiudi_py(o):
    """analisi ottima all'indietro sul costo in bit (letterale 9, copia 17)"""
    o=bytes(o); N=len(o); tab={}; mig=[(0,0)]*N
    for i in range(N):
        c=o[i:i+3]
        if len(c)==3:
            v=tab.setdefault(c,[]); L=Q=0
            for j in reversed(v[-400:]):
                if i-j>1024: break
                l=3; m=min(64,N-i)
                while l<m and o[j+l]==o[i+l]: l+=1
                if l>L: L,Q=l,i-j
                if L==m: break
            mig[i]=(L,Q); v.append(i)
    costo=[0]*(N+1); s=[1]*N
    for i in range(N-1,-1,-1):
        costo[i]=9+costo[i+1]
        for l in range(3,mig[i][0]+1):
            if 17+costo[i+l]<costo[i]: costo[i]=17+costo[i+l]; s[i]=l
    r=bytearray(); g=[]; n=i=0
    def scarica():
        r.append(sum(128>>k for k,x in enumerate(g) if len(x)==2)); [r.extend(x) for x in g]; g.clear()
    while i<N:
        l=s[i]
        g.append(bytes([o[i]]) if l==1 else ((l-1)<<10|(mig[i][1]-1)).to_bytes(2,'big')); i+=l; n+=1
        if len(g)==8: scarica()
    if g: scarica()
    assert n<65536
    return n.to_bytes(2,'little')+bytes(r)

def chiudi(o):
    """versione veloce in C (lzc.c); se manca la libreria usa quella in Python"""
    import ctypes,os
    try: l=ctypes.CDLL(os.path.dirname(os.path.abspath(__file__))+'/lzc.dylib')
    except OSError: return chiudi_py(o)
    r=ctypes.create_string_buffer(len(o)*9//8+16); n=l.chiudi(bytes(o),len(o),r); assert n>0
    r=r.raw[:n]; assert apri(r)[0]==bytes(o); return r
