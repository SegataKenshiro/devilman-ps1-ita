"""tas.py <stato> <uscita> "<comandi>" [ita|eng] : gioca un tratto con soli tasti, partendo da uno stato, e salva foto e stato.
Comandi separati da ';' : va X Z | gira ANGOLO | TASTI/n (premuti n fotogrammi, es. Q/6) | = n (aspetta)
Direzione: angolo 0 = verso -Z, 1024 = verso -X. DX aumenta l'angolo di 32 a fotogramma; SU = 7 unita' a fotogramma."""
import sys,os,math,struct,subprocess
import stato
Q=os.path.dirname(os.path.abspath(__file__));os.chdir(Q+'/../lavoro')
def dove(f):
    r=stato.ram(f);h=lambda a:struct.unpack_from('<h',r,a&0x1fffff)[0]
    return h(0x8009a738),h(0x8009a740),h(0x801189aa)
def copione(p,com):
    x,z,a=p;t=40;o=[]
    def giu(k,n):
        nonlocal t
        o.append(f'{t}-{t+n} {k}');t+=n
    def gira(b):
        nonlocal a,t
        d=(b-a+2048)%4096-2048;n=round(abs(d)/32)
        if n: giu('DX' if d>0 else 'SX',n);a+=32*n*(1 if d>0 else -1);t+=3
    for c in filter(None,(c.strip() for c in com.split(';'))):
        w=c.split()
        if w[0]=='va':
            X,Z=float(w[1]),float(w[2]);gira(math.atan2(x-X,z-Z)/math.pi*2048%4096);giu('SU',max(1,round(math.hypot(X-x,Z-z)/7)));x,z=X,Z;t+=8
        elif w[0]=='gira':gira(int(w[1]))
        elif w[0]=='=':t+=int(w[1])
        else:
            k,n=c.split('/');giu(k,int(n));t+=6
    return '; '.join(o) or '0',t
if __name__=='__main__':
    s,u,com=sys.argv[1:4];l=(sys.argv[4] if len(sys.argv)>4 else 'ita')
    s=f'prove/{s}.mca';p=dove(s);c,t=copione(p,com);sec=3+t/330
    r=subprocess.run(['zsh','../strumenti/gira.sh',f'{os.getcwd()}/disco-{l}/Devilman {l.upper()}.cue',f'{sec:.1f}',u,os.environ.get('FPS','1'),c,s],capture_output=True,text=True)
    print(u,'da',p,'fotogrammi',t,'secondi',round(sec,1),'->',dove(f'prove/{u}.mca'),r.stdout.split()[-1],r.stderr[-200:])
