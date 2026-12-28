"""patch_comandi.py ita|eng : patch dei comandi moderni (di prova) da applicare SOPRA la traccia 1 gia' tradotta; verifica con l'applicatore e controlla EDC/ECC."""
import os,sys,hashlib,zlib,subprocess
Q=os.path.dirname(os.path.abspath(__file__));os.chdir(Q+'/../lavoro');sys.path.insert(0,Q);sys.path.insert(0,Q+'/../lavoro')
import settore
n=sys.argv[1];it=n=='ita';atteso=dict(ita='25a030bcca3bebc8a7abb842177c12af',eng='8aec01a370885a39368184ebb17fdd97')[n]
S=f'disco-{n}/Devilman {n.upper()}.bin';D=f'disco-{n}-moderni/Devilman {n.upper()}.bin';a=open(S,'rb').read();assert hashlib.md5(a).hexdigest()==atteso
c='../patch-comandi-prova/'+('Italiano' if it else 'English');p=c+'/Devilman '+('[Comandi moderni ITA, prova 2].xdelta' if it else '[Modern controls ENG, test 2].xdelta')
subprocess.run([sys.executable,Q+'/crea_patch.py',S,D,p],check=True)
subprocess.run([sys.executable,'-I',Q+'/vcdiff.py',S,p,f'verifica/{n}-moderni.bin'],check=True,stdout=subprocess.DEVNULL)
b=open(f'verifica/{n}-moderni.bin','rb').read();assert b==open(D,'rb').read() and len(b)==len(a)==184702560
z=[i for i in range(0,len(b),2352) if b[i:i+2352]!=a[i:i+2352]];assert all(settore.ripara(b[i:i+2352])==b[i:i+2352] for i in z)
h='  MD5    %s\n  SHA-1  %s\n  CRC32  %08x\n'%(hashlib.md5(b).hexdigest(),hashlib.sha1(b).hexdigest(),zlib.crc32(b))
t=open(Q+f'/../testo/leggimi-comandi-{n}.txt',encoding='utf8').read().replace('@PARTENZA',atteso).replace('@RISULTATO',h.rstrip())
open(c+('/LEGGIMI.txt' if it else '/README.txt'),'w',encoding='utf8').write(t)
print(n,'patch identica; settori cambiati rispetto alla traduzione',len(z),'EDC/ECC ok\n'+h)
