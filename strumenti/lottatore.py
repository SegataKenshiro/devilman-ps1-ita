"""lottatore.py <nome> <stato> <oggetto nemico> <1 moderno|0 classico> <secondi> : giocatore automatico dentro il gioco, energia vera.
Moderno: croce verso il nemico rispetto alla telecamera. Classico: gira e avanza. Vicino: quadrato, quadrato, X. Diario ogni 30 fotogrammi.
R=distanza di lotta, TRAS=1 SELECT all'inizio (trasformazione), GIRO=fotogrammi del ciclo, FUGA=fotogrammi di allontanamento dopo ogni ciclo"""
import sys,os,struct,math,subprocess,re,json
from mipsasm import Asm
import stato
Q=os.path.dirname(os.path.abspath(__file__)); os.chdir(Q+'/../lavoro')
nome,st,nem,modo,sec=sys.argv[1],sys.argv[2],[int(x,16) for x in sys.argv[3].split(',')],int(sys.argv[4]),sys.argv[5]
R=int(os.environ.get('R','450')); TRAS=int(os.environ.get('TRAS','0')); GIRO=int(os.environ.get('GIRO','48')); FUGA=int(os.environ.get('FUGA','0')); IO=0x8010e630; nem,nem2=nem[0],nem[-1]; A1=int(os.environ.get('A1','80'),16); A2=int(os.environ.get('A2','40'),16); MV=json.load(open('unica.json'))['exe']['modo']
K=[0x1000,0x3000,0x2000,0x6000,0x4000,0xc000,0x8000,0x9000]   # su, su-dx, dx, giu-dx, giu, giu-sx, sx, su-sx
def dot(ang,ris): return f''' srl {ang},{ang},5
 andi {ang},{ang},0x7e
 la t8,seno
 addu t9,t8,{ang}
 lh t9,0(t9)
 addiu {ang},{ang},32
 andi {ang},{ang},0x7e
 addu t8,t8,{ang}
 lh t8,0(t8)
 mult t9,a0
 mflo t9
 nop
 nop
 mult t8,a1
 mflo t8
 addu {ris},t8,t9
'''
moderno=''' lui t0,0x8007
 lw t0,0x6ae4(t0)
 li v1,0x80000001
 lhu t1,30(t0)
 move t2,zero
 move t3,zero
mk: sll t4,t2,9
 addu t4,t4,t1
'''+dot('t4','t5')+''' slt t6,v1,t5
 beqz t6,mn
 nop
 move v1,t5
 move t3,t2
mn: addiu t2,t2,1
 slti t6,t2,8
 bnez t6,mk
 nop
 addu t3,t3,a3
 andi t3,t3,7
 la t4,tasti
 sll t3,t3,1
 addu t4,t4,t3
 lhu v1,0(t4)
'''
classico=''' li t0,%d
 lhu t1,62(t0)
 nop
 addiu t4,t1,2048
'''%IO+dot('t4','t5')+' addiu t4,t1,3072\n'+dot('t4','t6')+''' beqz a3,cdav
 nop
 b cfin
 ori v1,zero,0x4000
cdav: bltz t5,cgira
 sra t7,t5,1
 bltz t6,cneg
 nop
 b cass
 move t2,t6
cneg: subu t2,zero,t6
cass: slt t7,t2,t7
 beqz t7,cgira
 nop
 b cfin
 ori v1,zero,0x1000
cgira: bltz t6,cfin
 ori v1,zero,0x8000
 ori v1,zero,0x2000
cfin: nop
'''
a=Asm(0x8000e800); a.add(f'''
 addiu sp,sp,-64
 sw v0,0(sp)
 sw a0,4(sp)
 sw a1,8(sp)
 sw a2,12(sp)
 sw a3,16(sp)
 sw t5,20(sp)
 sw t6,24(sp)
 sw t7,28(sp)
 sw t8,32(sp)
 sw t9,36(sp)
 li t0,0x8000f200
 lw a2,0(t0)
 nop
 addiu a2,a2,1
 sw a2,0(t0)
 addiu t1,zero,{TRAS}
 beqz t1,niente
 nop
 li t1,0x8010e850
 lw t1,0(t1)
 nop
 xori t1,t1,0x17
 sltiu t1,t1,1
 andi t2,a2,127
 bnez t1,niente
{' addiu t2,a2,-40' if TRAS==2 else ''}
{' bltz t2,fine' if TRAS==2 else ''}
{' move v1,zero' if TRAS==2 else ''}
 slti t1,t2,12
 beqz t1,niente
 slti t1,t2,4
 beqz t1,fine
 move v1,zero
 b fine
 ori v1,zero,0x100
niente: li t0,{IO}
 li t1,{nem}
 lw t2,16(t1)
 nop
 bgtz t2,vivo
 nop
 li t1,{nem2}
vivo: lw a0,44(t1)
 lw t2,44(t0)
 lw a1,52(t1)
 lw t3,52(t0)
 subu a0,a0,t2
 subu a1,a1,t3
 mult a0,a0
 mflo t4
 nop
 nop
 mult a1,a1
 mflo t5
 nop
 addu t4,t4,t5
 sw t4,40(sp)
 li t5,{R*R}
 slt t5,t4,t5
 sw t5,44(sp)
 move a3,zero
 addiu t6,zero,{GIRO+FUGA}
 divu a2,t6
 mfhi t7
 sw t7,48(sp)
 addiu t6,zero,{GIRO}
 slt t6,t7,t6
 bnez t6,scegli
 nop
 addiu a3,zero,4
scegli: nop
{moderno if modo else classico}
 lw t5,44(sp)
 lw t7,48(sp)
 beqz t5,scrivi
 nop
 bnez a3,scrivi
 andi t7,t7,15
 slti t6,t7,8
 bnez t6,scrivi          ; prima si gira verso il nemico
 slti t6,t7,12
 beqz t6,vuoto
 lw t7,48(sp)
 ori v1,zero,{A1}
 slti t6,t7,32
 bnez t6,scrivi
 nop
 b scrivi
 ori v1,zero,{A2}
vuoto: move v1,zero
scrivi: li t0,0x8000f200
 lw t2,4(t0)
 addiu t1,zero,60
 divu a2,t1
 mfhi t1
 bnez t1,fine
 sltiu t1,t2,430
 beqz t1,fine
 addiu t1,t2,1
 sw t1,4(t0)
 sll t2,t2,3
 addu t2,t2,t0
 li t3,{IO}
 lw t4,16(t3)
 li t3,{nem}
 lw t5,16(t3)
 li t3,{nem2}
 lw t3,16(t3)
 sh t4,8(t2)
{' move t3,zero' if nem==nem2 else ''}
 bgtz t3,altro
 nop
 move t3,zero
altro: bgtz t5,somma
 nop
 move t5,zero
somma: addu t5,t5,t3
 sra t5,t5,2
 sh t5,10(t2)
 lw t6,40(sp)
 nop
 srl t6,t6,10
 sh t6,12(t2)
 sh v1,14(t2)
fine: lw v0,0(sp)
 lw a0,4(sp)
 lw a1,8(sp)
 lw a2,12(sp)
 lw a3,16(sp)
 lw t5,20(sp)
 lw t6,24(sp)
 lw t7,28(sp)
 lw t8,32(sp)
 lw t9,36(sp)
 jr ra
 addiu sp,sp,64
seno: .half {','.join(str(round(4096*math.sin(2*math.pi*i/64))) for i in range(64))}
tasti: .half {','.join(map(str,K))}
'''); b=a.build(); b+=b'\0'*(-len(b)%4); assert 0x8000e800+len(b)<=0x8000f1f0,len(b)
w=[(0x8000e800+i,struct.unpack_from('<I',b,i)[0]) for i in range(0,len(b),4)]+[(0x8001a07c,0x0c000000|(0x8000e800>>2&0x3ffffff)),(0x8001a080,0),(0x80011f0c,3<<26|(0x801f3000>>2&0x3ffffff)),(MV,modo)]
if TRAS: w.append((0x8009ad78,0x01000000))
H=f'{os.getcwd()}/mednafen-prove/{nome}'; os.makedirs(H+'/cheats',exist_ok=True)
# lo stato riparte col contatore a zero
import gzip
g=open(st,'rb').read(); d=bytearray(gzip.decompress(g) if g[:2]==b'\x1f\x8b' else g); r=stato.ram(st); o=d.find(bytes(r[0x1f3400:0x1f4400]))-0x1f3400; assert bytes(d[o:o+0x200000])==bytes(r)
d[o+0xf200:o+0x10000]=bytes(0xe00)
if TRAS: d[o+0x10e648:o+0x10e64c]=struct.pack('<I',0x15f8)   # SP di partenza, una volta sola
S=f'prove/{nome}-k.mca'; open(S,'wb').write(gzip.compress(bytes(d),1))
sh=open(Q+'/gira2.sh').read(); assert 'python3 ../strumenti/pilota.py $MD "$5"' in sh
t=Q+f'/../lavoro/.lotta-{nome}.sh'; open(t,'w').write(sh.replace('cd ${0:A:h}/../lavoro','cd "%s"'%os.getcwd()).replace('python3 ../strumenti/pilota.py $MD "$5"','cp "$5" $H/cheats/psx.cht'))
c=f'prove/{nome}.cht'; open(c,'w').write('[deadb9e45909ced03cb3df55692d8826]\n'+''.join(f'R A 4 L 0 {x&0x1fffff:08x} {v&0xffffffff:016x} p{i}\n\n' for i,(x,v) in enumerate(w)))
p=subprocess.run(['zsh',t,os.getcwd()+'/disco-unico/Devilman.cue',sec,nome,os.environ.get('FPS','0.4'),c,S],capture_output=True,text=True,env=dict(os.environ,SALTA='0',FOGLIO='8x6')); os.remove(t)
r=stato.ram(f'prove/{nome}.mca'); n=struct.unpack_from('<I',r,0xf204)[0]; f=struct.unpack_from('<I',r,0xf200)[0]
DOPPIO=0
E=[struct.unpack_from('<hhHH',r,0xf208+8*i) for i in range(n)]
print(nome,'moderno' if modo else 'classico','fotogrammi',f,'campioni',n,'| mia',E[0][0],'->',E[-1][0],'min',min(e[0] for e in E),'| nemico',E[0][1]*4//(1+DOPPIO),'->',E[-1][1]*4//(1+DOPPIO),'| morto al fotogramma',next((i*60 for i,e in enumerate(E) if i and e[1]<=0),None),'| vicino',sum(e[2]*1024<R*R for e in E),'di',n,'Devilman',struct.unpack_from('<I',r,0x10e850)[0]==0x17,'stanza',struct.unpack_from('<i',r,0x9ad0c)[0])
if os.environ.get('TUTTO'): print([(i*60,e[0],e[1]*4,round(math.sqrt(e[2]*1024)),hex(e[3])) for i,e in enumerate(E)][::int(os.environ['TUTTO'])])
