#!/usr/bin/env python3
"""Legge un disco PS1 (bin MODE2/2352), senza mai modificarlo.
disco.py info <bin>             seriale, volume, impronte
disco.py elenco <bin>           lba, byte, tipo (dati / XA-STR), percorso
disco.py estrai <bin> <cartella>  file di dati a 2048 byte/settore; quelli con settori Form 2 restano grezzi (.raw2352)
"""
import sys,os,struct,hashlib,zlib,mmap
def apri(p):
    f=open(p,'rb'); m=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
    assert m[:12]==b'\0'+b'\xff'*10+b'\0','non sembra un bin da 2352 byte per settore'
    assert m[15]==2,'la prima traccia non e\' MODE2'
    return m
def sett(m,l): return m[l*2352+24:l*2352+24+2048]
def leggi(m,l,n): return b''.join(sett(m,l+i) for i in range((n+2047)//2048))[:n]
def forma2(m,l,n):
    """quanti settori del file sono Form 2 (audio XA / video)"""
    tot=len(m)//2352; return sum(1 for i in range((n+2047)//2048) if l+i<tot and m[(l+i)*2352+18]&0x20)
def giro(m,l,n,base='',visti=None):
    visti=visti if visti is not None else set()
    if l in visti: return
    visti.add(l); d=leggi(m,l,n)
    for s in range(0,len(d),2048):
        i=s
        while i<s+2048 and d[i]:
            r=d[i:i+d[i]]; i+=d[i]; nome=r[33:33+r[32]]
            if nome in(b'\0',b'\1'): continue
            ll,=struct.unpack_from('<I',r,2); nn,=struct.unpack_from('<I',r,10); p=base+nome.decode('latin1').split(';')[0]
            if r[25]&2: yield from giro(m,ll,nn,p+'/',visti)
            else: yield ll,nn,p
def elenco(m):
    v=sett(m,16); assert v[1:6]==b'CD001'
    return sorted(giro(m,*struct.unpack_from('<I',v,158),struct.unpack_from('<I',v,166)[0]))
if __name__=='__main__':
    c,p=sys.argv[1:3]; m=apri(p); e=elenco(m)
    if c=='info':
        v=sett(m,16); print('byte',len(m),'settori',len(m)/2352,'| settori nel volume',struct.unpack_from('<I',v,80)[0])
        print('volume',v[40:72].decode('latin1').strip(),'| data',v[813:829].decode('latin1'))
        for l,n,q in e:
            if q.upper()=='SYSTEM.CNF': print(leggi(m,l,n).decode('latin1'))
        h=[hashlib.md5(),hashlib.sha1()]; k=0
        for i in range(0,len(m),1<<24):
            b=m[i:i+(1<<24)]; k=zlib.crc32(b,k); [x.update(b) for x in h]
        print('CRC32 %08X MD5 %s SHA1 %s'%(k,h[0].hexdigest(),h[1].hexdigest()))
    for l,n,q in e if c!='info' else []:
        f2=forma2(m,l,n)
        if c=='elenco': print(f'{l:7} {n:10} {"XA/STR %d"%f2 if f2 else "dati":14} {q}')
        else:
            o=os.path.join(sys.argv[3],q+('.raw2352' if f2 else '')); os.makedirs(os.path.dirname(o),exist_ok=True)
            open(o,'wb').write(m[l*2352:(l+(n+2047)//2048)*2352] if f2 else leggi(m,l,n))
