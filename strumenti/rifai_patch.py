"""rifai_patch.py : ricrea le due patch dai dischi costruiti, le applica alla copia pulita, controlla EDC/ECC e aggiorna le impronte nei LEGGIMI."""
import os,re,hashlib,zlib,subprocess,sys
Q=os.path.dirname(os.path.abspath(__file__));os.chdir(Q+'/../lavoro')
import settore
O='originale/Devil Man (Japan) (Track 1).bin';a=open('verifica/pulita.bin','rb').read()
assert hashlib.md5(a).hexdigest()=='cfae8a0bad1d83189373bd7740002079'
for n,N,c,f,tit in(('ita','Italian','Italiano','LEGGIMI.txt','Risultato atteso'),('eng','English','English','README.txt','Expected result')):
    p=f'../patch/{c}/Devil Man (Japan) (Track 1) [{N} Translation v1.0 Segata Kenshiro].xdelta';d=f'disco-{n}/Devilman {n.upper()}.bin'
    subprocess.run([sys.executable,'../strumenti/crea_patch.py',O,d,p],check=True)
    subprocess.run([sys.executable,'-I','../strumenti/vcdiff.py','verifica/pulita.bin',p,f'verifica/{n}.bin'],check=True,stdout=subprocess.DEVNULL)
    b=open(f'verifica/{n}.bin','rb').read();assert b==open(d,'rb').read(),'patch diversa'
    k=e=0
    for i in range(0,len(b),2352):
        if b[i:i+2352]!=a[i:i+2352]:k+=1;e+=settore.ripara(b[i:i+2352])!=b[i:i+2352]
    assert e==0
    h=[hashlib.md5(b).hexdigest(),hashlib.sha1(b).hexdigest(),'%08x'%zlib.crc32(b)];g=f'../patch/{c}/{f}';t=open(g).read();i=t.index(tit);q=t[i:]
    for z,v in zip(('MD5','SHA-1','CRC32'),h):q=re.sub(r'('+z+r' +)\w+',r'\g<1>'+v,q,count=1)
    open(g,'w').write(t[:i]+q);print(n,'patch identica, settori',k,'EDC/ECC ok',*h)
