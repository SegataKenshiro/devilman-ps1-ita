"""giro_mod.py <ita|eng> <1|2> <passo> <resto> [punti per stanza]: entra in ogni stanza e prova le 8 direzioni coi comandi moderni; confronta angolo e telecamera. Esiti in lavoro/prove/gmod-<ling>-<cap>/"""
import sys,os,struct,subprocess,math
l,cap,pa,re=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);np_=int(sys.argv[5]) if len(sys.argv)>5 else 1
sys.argv=['giro',l];Q=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Q)
import giro,stato,stato_mod       # giro porta in lavoro/
O=f'prove/gmod-{l}-{cap}';os.makedirs(O,exist_ok=True)
DIR=[('SU',0x1000,0),('DX',0x2000,1024),('GIU',0x4000,2048),('SX',0x8000,3072),('SU DX',0x3000,512),('GIU DX',0x6000,1536),('GIU SX',0xc000,2560),('SU SX',0x9000,3584)]
AT=int(os.environ.get('ATTESA','0'));SOLO=[int(x) for x in os.environ.get('SOLO','').split()]
COP='40-46 Q; '+('' if cap==1 else '60-66 Q; 700-706 Q; ')+'; '.join(f'{(420 if cap==1 else 900)+AT+90*i}-{(480 if cap==1 else 960)+AT+90*i} {n}' for i,(n,_,_) in enumerate(DIR))
lista=[]
if cap==1:
    st=giro.st;T=0x800bd984;c={};R0=stato.ram(st);C={}
    for i in range(99):
        e=struct.unpack_from('<ii2h4B2i6h',R0,0xbd0cc+36*i);C.setdefault(e[7],(e[8],e[9],e[5]))
    for s in (4,9,34,35,5,7,14,17,18,27,29,30,37):
        if s in SOLO:
            x,z,d=C.get(s,(1500,-1500,0));lista.append((s,900+s,f'{T+12:x}={0x02|(d%4)<<8|s<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x}'))
    for n,(s,i,m,x,z,b,h,d,d2) in enumerate(giro.P):
        if i is None or c.get(i,0)>=np_:continue
        c[i]=c.get(i,0)+1;lista.append((i,n,f'{T+12:x}={0x02|(d%4)<<8|i<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x}'))
else:
    st=f"prove/{'n2c' if l=='ita' else 'e2c'}.mca";r=stato.ram(st);arr={};h=lambda v:'%08x'%(v&0xffffffff)
    for i in range(141):
        e=struct.unpack_from('<ii2h4B2i6h',r,0xef8ac+36*i)
        if 0<=e[7]<54 and 50<=e[2]<=2000 and 50<=e[3]<=2000 and max(abs(e[8]),abs(e[9]))<60000: arr.setdefault(e[7],(e[8],e[9],e[5]))
    for s in sorted(arr):
        x,z,d=arr[s];lista.append((s,s,f'800ef8ac={h(2908)},800ef8b0={h(-2598)},800ef8b4=02580258,800ef8b8={s:02x}00{d&255:02x}00,800ef8bc={h(x)},800ef8c0={h(z)}'))
if SOLO:lista=[q for q in lista if q[0] in SOLO];O+=os.environ.get('CODA','-bis');os.makedirs(O,exist_ok=True)
S=f'prove/gm{l}{cap}{re}.mca';stato_mod.fai(st,l,S,int(os.environ.get('MODO','1')))
X=subprocess.run([sys.executable,Q+'/diario2.py','scrivi','a' if cap==1 else 'd'],capture_output=True,text=True).stdout.strip()
R=stato.ram(S);u1=f'gmod{l}{cap}{re}';MUOVE=lambda r:len({struct.unpack_from('<hh',r,0xf200+16*i) for i in range(120,220) if struct.unpack_from('<H',r,0xf208+16*i)[0]&0xf000})
def giudica(r):
    v=[struct.unpack_from('<hhhhHh',r,0xf200+16*i) for i in range(220)];o=[];tot=0
    for n,k,d in DIR:
        I=[i for i,e in enumerate(v) if e[4]==k]
        if len(I)<2:o.append(n+':?');continue
        a=v[I[-1]][2];cam=[v[i][5] for i in range(max(0,I[0]-1),I[-1]+1)];err=min(abs((a-(q+2048+d)+2048)%4096-2048) for q in cam)
        p=math.hypot(v[I[-1]][0]-v[I[0]][0],v[I[-1]][1]-v[I[0]][1]);st=sorted({v[i][3] for i in I})
        if err<=100:tot+=1;o.append('%s:ok%s'%(n,'' if p>20 else ' muro'))
        else:o.append('%s:NO(%d stati %s passo %d)'%(n,err,st,p))
    return tot,o
for k,(s,n,ex) in enumerate(lista):
    if k%pa!=re or os.path.exists(f'{O}/{n:03}.png'):continue
    for prova in range(3):
        if os.path.exists(f'prove/{u1}.png'):os.remove(f'prove/{u1}.png')
        subprocess.run(['zsh',Q+'/gira2.sh',f'{os.getcwd()}/disco-{l}-moderni/Devilman {l.upper()}.cue',str((6 if cap==1 else 7.5)+AT/500),u1,'1.5',COP,S],capture_output=True,env=dict(os.environ,EXTRA=ex+','+X,FOGLIO='8x5'))
        if os.path.exists(f'prove/{u1}.png'):break
    else:print(s,n,'NON PARTITO',flush=True);continue
    r=stato.ram(f'prove/{u1}.mca');dv=[i for i in range(0x1f3000,0x1fc800) if r[i]!=R[i]]
    os.replace(f'prove/{u1}.png',f'{O}/{n:03}.png');os.replace(f'prove/{u1}.mca',f'{O}/{n:03}.mca')
    t,o=giudica(r);q=f'stanza {s} (ora {struct.unpack_from("<i",r,0x9ad0c)[0]}) punto {n}: {t}/8 | {" ".join(o)} | posizioni diverse {MUOVE(r)} | byte cambiati nel codice {len(dv)}'
    print(q,flush=True);open(f'{O}/esiti-{re}.txt','a').write(q+'\n')
