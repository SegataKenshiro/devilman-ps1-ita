"""Scrive file modificati in una COPIA del disco, senza spostare niente. applica(bin originale, bin nuovo, {percorso: dati})"""
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import disco,settore
def applica(orig,dst,mod,vuoti=None):   # vuoti = {LBA: dati} nei settori liberi
    subprocess.run(['cp','-c',orig,dst]).returncode and subprocess.run(['cp',orig,dst],check=True)
    os.chmod(dst,0o644); m=disco.apri(orig); el={p:(l,n) for l,n,p in disco.elenco(m)}; k=0
    with open(dst,'r+b') as f:
        for p,d in mod.items():
            l,n=el[p]; assert len(d)==n,(p,len(d),n)
            v=disco.leggi(m,l,n)
            for i in range(0,n,2048):
                if d[i:i+2048]!=v[i:i+2048]:
                    s=bytearray(m[(l+i//2048)*2352:(l+i//2048+1)*2352]); b=d[i:i+2048]; s[24:24+len(b)]=b
                    f.seek((l+i//2048)*2352); f.write(settore.ripara(s)); k+=1
        for l,d in (vuoti or {}).items():
            for i in range(0,len(d),2048):
                s=bytearray(m[(l+i//2048)*2352:(l+i//2048+1)*2352]); assert not any(s[24:2072]),('settore non vuoto',l)
                s[16:24]=b'\0\0\x08\0'*2; s[24:2072]=d[i:i+2048].ljust(2048,b'\0'); f.seek((l+i//2048)*2352); f.write(settore.ripara(s)); k+=1
    return k
if __name__=='__main__':   # controllo: rifare EDC/ECC di settori intatti deve dare gli stessi byte
    m=disco.apri(sys.argv[1]); ok=0
    for l in(16,24,3000,31606,42692,69835,70098,77000):
        s=m[l*2352:(l+1)*2352]; assert settore.ripara(s)==s,l; ok+=1
    print('EDC/ECC identici su',ok,'settori')
