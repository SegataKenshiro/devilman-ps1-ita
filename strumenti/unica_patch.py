"""unica_patch.py : patch unica (dal bin giapponese) in patch-unica/, verificata con l'applicatore; scrive LEGGIMI e README con le impronte."""
import os,sys,hashlib,zlib,subprocess
Q=os.path.dirname(os.path.abspath(__file__)); os.chdir(Q+'/../lavoro'); sys.path.insert(0,Q); sys.path.insert(0,Q+'/../lavoro')
import settore
S='originale/Devil Man (Japan) (Track 1).bin'; D='disco-unico/Devilman.bin'; a=open(S,'rb').read(); assert hashlib.md5(a).hexdigest()=='cfae8a0bad1d83189373bd7740002079'
c='../patch-unica'; os.makedirs(c,exist_ok=True); p=c+'/Devil Man (Japan) (Track 1) [English + Italian v1.0 beta Segata Kenshiro].xdelta'
subprocess.run([sys.executable,Q+'/crea_patch.py',S,D,p],check=True)
subprocess.run([sys.executable,'-I',Q+'/vcdiff.py',S,p,'verifica/unica.bin'],check=True,stdout=subprocess.DEVNULL)
b=open('verifica/unica.bin','rb').read(); assert b==open(D,'rb').read() and len(b)==len(a)==184702560
z=[i for i in range(0,len(b),2352) if b[i:i+2352]!=a[i:i+2352]]; assert all(settore.ripara(b[i:i+2352])==b[i:i+2352] for i in z)
h='  MD5    %s\n  SHA-1  %s\n  CRC32  %08x'%(hashlib.md5(b).hexdigest(),hashlib.sha1(b).hexdigest(),zlib.crc32(b))
for f,g in(('ita','LEGGIMI.txt'),('eng','README.txt')): open(f'{c}/{g}','w',encoding='utf8').write(open(Q+f'/../testo/leggimi-unica-{f}.txt',encoding='utf8').read().replace('@RISULTATO',h))
print('patch',os.path.getsize(p),'identica; settori',len(z),'EDC/ECC ok\n'+h)
