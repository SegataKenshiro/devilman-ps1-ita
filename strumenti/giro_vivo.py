"""giro_vivo.py <resto> <stanza>... : cap. 2 sul disco unico, energia bloccata, 8 direzioni ripetute; registra solo gli istanti in cui il personaggio si muove.
MODO=0/1, SEC=secondi reali, LING=ita/eng. Esiti: per direzione, movimenti giusti/totali rispetto alla telecamera."""
import sys,os,struct,subprocess,math
from mipsasm import Asm
import stato,stato_unico
Q=os.path.dirname(os.path.abspath(__file__)); os.chdir(Q+'/../lavoro'); re_=sys.argv[1]; modo=int(os.environ.get('MODO','1')); l=os.environ.get('LING','ita'); SEC=os.environ.get('SEC','20')
DIR=[('SU',0x1000,0),('GIU',0x4000,180),('DX',0x2000,90),('SX',0x8000,270),('SU DX',0x3000,45),('GIU SX',0xc000,225),('SU SX',0x9000,315),('GIU DX',0x6000,135)]
a=Asm(0x8000f0a0); a.add('''
 li t0,0x800fe5e0
 lw t1,0(t0)
 li t2,0x8000f1f0
 beqz t1,via
 lw t3,0(t2)
 addiu t4,zero,19200
 sw t4,16(t1)
 addiu t4,t3,1
 sw t4,0(t2)
 andi t4,t3,7
 bnez t4,via
 lw t5,44(t1)
 lw t6,52(t1)
 lh t7,8(t2)
 lh t8,10(t2)
 sh t5,8(t2)
 sh t6,10(t2)
 subu t5,t5,t7
 subu t6,t6,t8
 or t7,t5,t6
 beqz t7,via
 lui t9,0x8007
 lhu t8,0x6aac(t9)
 lw t0,4(t2)
 andi t8,t8,0xf000
 beqz t8,via
 sltiu t7,t0,220
 beqz t7,via
 sltiu t7,t3,%d'''%max(380,int(os.environ.get('DA','560'))-60)+'''
 bnez t7,via
 addiu t7,t0,1
 sw t7,4(t2)
 sll t0,t0,4
 li t4,0x8000f200
 addu t4,t4,t0
 sh t5,0(t4)
 sh t6,2(t4)
 lhu t5,62(t1)
 lw t6,0x6ae4(t9)
 sh t5,4(t4)
 sh t3,6(t4)
 lhu t6,30(t6)
 sh t8,8(t4)
 sh t6,10(t4)
via: j 0x801F3000
 nop
'''); b=a.build(); assert len(b)<=0x150,len(b)
X=','.join('%x=%x'%(0x8000f0a0+i,struct.unpack_from('<I',b,i)[0]) for i in range(0,len(b),4))+',80011f0c=%x'%(3<<26|(0x8000f0a0>>2&0x3ffffff))
st=f"prove/{'n2c' if l=='ita' else 'e2c'}.mca"; r=stato.ram(st); arr={}; h=lambda v:'%08x'%(v&0xffffffff)
for i in range(141):
    e=struct.unpack_from('<ii2h4B2i6h',r,0xef8ac+36*i)
    if 0<=e[7]<54 and 50<=e[2]<=2000 and 50<=e[3]<=2000 and max(abs(e[8]),abs(e[9]))<60000: arr.setdefault(e[7],(e[8],e[9],e[5]))
S=f'prove/gv{l}{re_}.mca'; stato_unico.fai(st,l,S,modo); O=f'prove/vivo-{l}-{modo}'; os.makedirs(O,exist_ok=True)
DA=int(os.environ.get('DA','560')); GIRI=int(os.environ.get('GIRI','10'))
C='40-46 Q; 60-66 Q'+''.join(f'; {q}-{q+6} {t}' for q in range(700,DA-60,150) for t in os.environ.get('SALTO','').split()); f=DA
while f<DA+60*8*GIRI: 
    for n,_,_ in DIR: C+=f'; {f}-{f+42} {n}'; f+=60
def esito(s):
    r=stato.ram(f'{O}/{s:03}.mca')
    fr,n=struct.unpack_from('<II',r,0xf1f0); E=[struct.unpack_from('<hhHHHh',r,0xf200+16*i) for i in range(min(n,220))]; o=[]; ok=0
    for nome,k,g in DIR:
        t=b_=0
        for i,(dx,dz,an,fm,ky,cam) in enumerate(E):
            if ky!=k or i==0 or E[i-1][4]!=k or fm-E[i-1][3]>42: continue     # il primo campione di ogni pressione e' la girata
            cs=[e[5] for e in E if e[4]==k and abs(e[3]-fm)<=42]; t+=1; b_+=min(abs((((an+2048-c)*360/4096)-g+180)%360-180) for c in cs)<=10
        o.append(f'{nome}:{b_}/{t}'); ok+=b_>0
    print(f'stanza {s} (fine {struct.unpack_from("<i",r,0x9ad0c)[0]}) fotogrammi {fr} direzioni confermate {ok}/8 | '+' '.join(o),flush=True)
for s in map(int,sys.argv[2:]):
    x,z,d=arr[s]; ex=f'800ef8ac={h(2908)},800ef8b0={h(-2598)},800ef8b4=02580258,800ef8b8={s:02x}00{d&255:02x}00,800ef8bc={h(x)},800ef8c0={h(z)}'; u=f'gv{l}{re_}u'
    p=subprocess.run(['zsh',Q+'/gira2.sh',f'{os.getcwd()}/disco-unico/Devilman.cue',SEC,u,'0.5',C,S],capture_output=True,text=True,env=dict(os.environ,EXTRA=ex+','+X,FOGLIO='8x6'))
    os.replace(f'prove/{u}.png',f'{O}/{s:03}.png'); os.replace(f'prove/{u}.mca',f'{O}/{s:03}.mca'); esito(s)
