"""stato_unico.py <stato vecchio> <ita|eng> <uscita> [modo] : porta uno stato dei dischi separati (con o senza comandi moderni) sul disco unico."""
import sys,json,gzip,struct,stato,disco,moderni as M,sottotitoli as T
L=T.QUI+'/../lavoro/'
def fai(a,l,c,modo=0):
    g=open(a,'rb').read(); d=bytearray(gzip.decompress(g) if g[:2]==b'\x1f\x8b' else g); r=stato.ram(a); o=d.find(bytes(r[0x1f3400:0x1f4400]))-0x1f3400; assert bytes(d[o:o+0x200000])==bytes(r)
    u=disco.apri(L+'disco-unico/Devilman.bin'); j=json.load(open(L+'unica.json')); la,le=j['comune'],j['exe']; it=l=='ita'
    m=lambda z,s:64470+z+s if it else None
    d[o+0x1f3000:o+0x1f4800]=disco.leggi(u,78384,6144); d[o+0x1f4800:o+0x1fc800]=disco.leggi(u,64470+860 if it else 78387,32768)
    v=disco.leggi(disco.apri(L+'originale/Devil Man (Japan) (Track 1).bin'),24,423936)[0x800:]; n=disco.leggi(u,24,423936)[0x800:]
    for i in range(0,len(n),4):
        if n[i:i+4]!=v[i:i+4]: d[o+0x10000+i:o+0x10004+i]=n[i:i+4]
    z=[]
    for f,p,w0,w1,x in M.ganci(la):
        k=o+(x&0x1fffff); w=struct.unpack_from('<I',d,k)[0]; hi=0x801f3000<=(w&0x3ffffff)<<2|0x80000000<0x801fc800 and w>>26 in(2,3)
        if w==w0 or hi: z.append((x,w1,k))
    s={x for x,_,_ in z}
    for x,w,k in z:
        if 0x800bc000<=x<0x800c2000 and not {0x800bcb98,0x800c1cc0,0x800bc6bc}<=s: continue
        struct.pack_into('<I',d,k,w)
        if x in(0x800bcb98,0x800bc6bc,0x801d1c7c): struct.pack_into('<I',d,k+4,0)
    struct.pack_into('<I',d,o+(le['modo']&0x1fffff),modo); struct.pack_into('<I',d,o+(le['lingua']&0x1fffff),int(it)); open(c,'wb').write(gzip.compress(bytes(d),1)); return sorted(hex(x) for x in s)
if __name__=='__main__': print(fai(*sys.argv[1:4],int(sys.argv[4]) if len(sys.argv)>4 else 0))
