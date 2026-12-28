"""controlla_ram.py <stato>... : lingua scelta e contenuto in memoria (testi, AKRPRG) devono andare d'accordo."""
import sys,struct,json,stato,disco,sottotitoli as T
L=T.QUI+'/../lavoro/'; j=json.load(open(L+'unica.json')); u=disco.apri(L+'disco-unico/Devilman.bin'); A={0:disco.leggi(u,31606,225356),1:disco.leggi(u,64470+677,225356)}; X={0:disco.leggi(u,78387,32768),1:disco.leggi(u,64470+860,32768)}
for f in sys.argv[1:]:
    r=stato.ram(f); w=lambda a:struct.unpack_from('<I',r,a&0x1fffff)[0]; l=w(j['exe']['lingua']); d=lambda a,b:sum(p!=q for p,q in zip(a,b))
    t=r[0x1f4800:0x1fc800]; k=r[0xb0000+0x14c71:0xb0000+0x14d9e]
    print(f[-12:],'lingua',l,'modo',w(j['exe']['modo']),'serie',w(0x8009ad08),'| testi: diversi da eng',d(t,X[0]),'da ita',d(t,X[1]),'| AKRPRG da eng',d(k,A[0][0x14c71:0x14d9e]),'da ita',d(k,A[1][0x14c71:0x14d9e]))
