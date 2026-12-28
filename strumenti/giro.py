"""giro.py [ita|eng] [da] [a] [passo] [resto] : dalla porta del salotto (stato porta-<ling>) va in ogni stanza, davanti a ogni punto da esaminare, preme Q.
Cambia SOLO in memoria la destinazione della porta 62. Salva prove/giro-<ling>/<n>.png e una riga in esiti-<resto>.txt (stanza, posizione, memoria dei sottotitoli intatta)."""
import sys,os,struct,subprocess
import stato
Q=os.path.dirname(os.path.abspath(__file__));os.chdir(Q+'/../lavoro')
l=sys.argv[1];da,a,pa,re=map(int,(sys.argv[2:6] if len(sys.argv)>5 else (0,999,1,0)))
st=f'prove/porta-{l}.mca';R=stato.ram(st);u=lambda f,p,r=R:struct.unpack_from(f,r,p&0x1fffff)
D=[u('<ii2h4B2i6h',0x800bd0cc+36*i) for i in range(99)];nome={}
for e in D:
    for j,g in enumerate(D):
        if (g[0],g[1])==(e[8],e[9]):nome[j]=e[7]
FISSI={1:1,5:5,7:8,13:14,16:19,19:22,29:35,30:36,31:37}
P=[]
for s in range(35):
    w=u('<19I',0x800c1de8-4+76*s);q=(w[1]-0x800bd0c8)//36
    ids=[nome[q+k] for k in range(w[0]) if q+k in nome] if q>=0 else []
    idn=ids[0] if ids else FISSI.get(s)
    p=w[5]+4+8      # id a +12 dopo il puntatore-4
    for k in range(w[4]):
        e=u('<3i2h3i',w[5]+12+40*k)
        P.append((s,idn)+e[:5]+(e[7] if 0<=e[7]<4 else 0,e[5]))
if __name__=='__main__':
    os.makedirs(f'prove/giro-{l}',exist_ok=True);T=0x800bd984
    for n,(s,idn,m,x,z,b,h,d,d2) in enumerate(P):
        if not da<=n<a or n%pa!=re or idn is None:continue
        if os.path.exists(f'prove/giro-{l}/{n:03}.png'):continue
        ex=f'{T+12:x}={0x02|(d%4)<<8|idn<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x}'
        u1=f'giro{l}{re}';E=dict(os.environ,EXTRA=ex)
        for prova in range(3):
            if os.path.exists(f'prove/{u1}.png'):os.remove(f'prove/{u1}.png')
            subprocess.run(['zsh','../strumenti/gira.sh',f'{os.getcwd()}/disco-{l}/Devilman {l.upper()}.cue','4.2',u1,'2','40-46 Q; 280-286 Q',st],capture_output=True,env=E)
            if os.path.exists(f'prove/{u1}.png'):break
        r=stato.ram(f'prove/{u1}.mca');v=lambda p:struct.unpack_from('<i',r,p&0x1fffff)[0]
        ok=all(r[c:c+k]==R[c:c+k] for c,k in((0x1f3000,0x7000),(0xbf80,0x1000)))
        os.replace(f'prove/{u1}.png',f'prove/giro-{l}/{n:03}.png')
        t=f'{n:03} riga {s} stanza {idn} punto {m} ({x},{z}) dir {d} -> stanza {v(0x8009ad0c)} pos {struct.unpack_from("<h",r,0x9a738)[0]},{struct.unpack_from("<h",r,0x9a740)[0]} memoria {"ok" if ok else "CAMBIATA"}'
        print(t,flush=True);open(f'prove/giro-{l}/esiti-{re}.txt','a').write(t+'\n')
