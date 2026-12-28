"""aggiorna_stato.py <stato.mca> <disco.bin> <uscita.mca>: mette nello stato i testi dei sottotitoli del disco dato (settori da LBA 78384 -> 0x801F3000)."""
import sys,gzip,stato
a,b,c=sys.argv[1:]; g=open(a,'rb').read(); z=g[:2]==b'\x1f\x8b'; d=bytearray(gzip.decompress(g) if z else g)
r=stato.ram(a); k=d.find(bytes(r[0x1f3400:0x1f3400+4096])); assert k>=0 and d.find(bytes(r[0x1f3400:0x1f3400+4096]),k+1)<0
o=k-0x1f3400; assert bytes(d[o:o+0x200000])==bytes(r)
f=open(b,'rb'); n=b''
for i in range(22):
    f.seek((78384+i)*2352+24); n+=f.read(2048)
n=n[:0xb000]; p=o+0x1f3000; v=bytes(d[p+0x370:p+0x390]); print('byte cambiati',sum(x!=y for x,y in zip(n,d[p:p+0xb000])))
d[p:p+0xb000]=n   # variabili azzerate: il codice si e' spostato
open(c,'wb').write(gzip.compress(bytes(d),1) if z else bytes(d))
