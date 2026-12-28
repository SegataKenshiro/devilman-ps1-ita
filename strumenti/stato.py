"""Legge lo stato di Mednafen (.mca): {sezione:{voce:byte}}; stato.py <mca> <uscita ram>"""
import gzip,struct,sys
def leggi(f):
    d=open(f,'rb').read()
    if d[:2]==b'\x1f\x8b': d=gzip.decompress(d)
    assert d[:8]==b'MDFNSVST',d[:8]
    p=32;out={}
    while p+36<=len(d):
        nome=d[p:p+32].split(b'\0')[0].decode('latin1');n=struct.unpack_from('<I',d,p+32)[0];p+=36
        sez=d[p:p+n];p+=n;v={};q=0
        while q<len(sez):
            l=sez[q];k=sez[q+1:q+1+l].split(b'\0')[0].decode('latin1');q+=1+l
            m=struct.unpack_from('<I',sez,q)[0];q+=4;v[k]=sez[q:q+m];q+=m
        out[nome]=v
    return out
def ram(f):
    for s,v in leggi(f).items():
        for k,b in v.items():
            if len(b)==0x200000:return b
    raise SystemExit('RAM non trovata')
if __name__=='__main__':
    for s,v in leggi(sys.argv[1]).items(): print(s,[(k,len(b)) for k,b in v.items() if len(b)>=1024])
    open(sys.argv[2],'wb').write(ram(sys.argv[1]))
