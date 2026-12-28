"""pilota.py <md5> "<fotogramma> TASTI; <fotogramma> TASTI; ..." : scrive i trucchi di Mednafen che sostituiscono il joypad 1.
Il conto dei fotogrammi parte da zero a ogni avvio (il contatore e' azzerato se la firma del copione cambia).
Tasti: START SEL X O Q T L1 R1 L2 R2 SU GIU SX DX. Una voce vuota = nessun tasto. 'a-b TASTI/n' = premuto a intermittenza ogni n."""
import sys,os,random
K=dict(L2=1,R2=2,L1=4,R1=8,T=0x10,O=0x20,X=0x40,Q=0x80,SEL=0x100,START=0x800,SU=0x1000,DX=0x2000,GIU=0x4000,SX=0x8000)
COD=0x8000E800;TAB=0x8000E900
fir=random.randrange(1,0x7fff)
P=[0x3c088000,0x3508e800, # t0=COD
 0x8d09fff0,0x8d0afff4,     # t1=conta t2=firma
 0x240b0000|fir,            # t3=firma nuova
 0x114b0002,0,              # beq t2,t3,+2
 0x00004821,                # t1=0
 0x25290001,0xad09fff0,0xad0bfff4,
 0x350a0100,                # t2=TAB (t0|0x100)
 0x00001821,                # v1=0
 0x8d4b0000,0,0x012b602b,0x15800004,0, # t3=[t2]; se t1<t3 fine
 0x8d430004,0x1000fff9,0x254a0008,
 0x03e00008,0]
def voci(s):
    r=[(0,0)]
    for x in s.replace('\n',';').split(';'):
        x=x.split('#')[0].split()
        if not x:continue
        n=None;t=x[1:]
        if t and '/' in t[-1]:t[-1],n=t[-1].split('/')
        v=0
        for k in t:v|=K[k.upper()]
        if '-' in x[0]:
            a,b=map(int,x[0].split('-'))
            if n:
                n=int(n)
                for q in range(a,b,n):r+=[(q,v),(q+min(4,n//2),0)]
            else:r+=[(a,v),(b,0)]
        else:r.append((int(x[0]),v))
    r.sort(key=lambda z:z[0]);return r+[(0xffffffff,0)]
q=os.path.join(os.environ.get('CASA') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'../lavoro/mednafen'),'cheats');os.makedirs(q,exist_ok=True)
o=[];w=lambda a,v:o.append(f'R A 4 L 0 {a&0x1fffff:08x} {v:016x} p{len(o)}')
V=voci(sys.argv[2]);assert len(V)<250,len(V)
for i,x in enumerate(P):w(COD+4*i,x)
for i,(f,v) in enumerate(V):w(TAB+8*i,f);w(TAB+8*i+4,v)
w(0x8001a07c,0x0c000000|(COD>>2&0x3ffffff));w(0x8001a080,0)
for x in filter(None,os.environ.get('EXTRA','').split(',')):
    a,v=x.split('=');w(int(a,16),int(v,16))   # es. EXTRA=8001a710=24020009 : nuova partita dal capitolo 2
open(q+'/psx.cht','w').write(f'[{sys.argv[1]}]\n'+''.join(x+'\n\n' for x in o));print(len(V),'voci')
