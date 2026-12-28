"""diario2.py scrivi a|d : stringa EXTRA che registra ogni 8 fotogrammi posizione, angolo, tasti e telecamera (a = Akira, d = Devilman)
   diario2.py leggi <stato>"""
import sys,os,struct,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mipsasm import Asm
B=0x8000f0a0;L=0x8000f200
if sys.argv[1]=='scrivi':
    P,X,Z,Y,S=dict(a=(0x80076b20,32,40,50,1334),d=(0x800fe5e0,44,52,62,828),m=(0x800fe5e0,44,52,62,828))[sys.argv[2]]
    COLPI='lui t7,0x8010\n lh t6,-6608(t7)\n lh t5,-6606(t7)\n sh t6,6(t4)\n sh t5,12(t4)\n' if sys.argv[2]=='m' else ''
    a=Asm(B);a.add(f'''
 li t0,{P}
 lw t1,0(t0)
 li t2,0x8000f1f0
 beqz t1,via
 lw t3,0(t2)
 nop
 addiu t4,t3,1
 sw t4,0(t2)
 andi t4,t3,{3 if sys.argv[2]=='m' else 7}
 bnez t4,via
 srl t3,t3,{2 if sys.argv[2]=='m' else 3}
 sltiu t4,t3,220
 beqz t4,via
 sll t3,t3,4
 li t4,{L}
 addu t4,t4,t3
 lw t5,{X}(t1)
 lw t6,{Z}(t1)
 sh t5,0(t4)
 sh t6,2(t4)
 lhu t5,{Y}(t1)
 lhu t6,{S}(t1)
 sh t5,4(t4)
 sh t6,6(t4)
 lui t7,0x8007
 lhu t5,0x6aac(t7)
 lw t6,0x6ae4(t7)
 sh t5,8(t4)
 lhu t6,30(t6)
 nop
 sh t6,10(t4)
{COLPI}via: j 0x801F3000
 nop
''');b=a.build();assert B+len(b)<=0x8000f1f0
    print(','.join('%x=%x'%(B+i,struct.unpack_from('<I',b,i)[0]) for i in range(0,len(b),4))+',80011f0c=%x'%(3<<26|(B>>2&0x3ffffff)))
else:
    import stato;r=stato.ram(sys.argv[2]);u=None;N={0x1000:'SU',0x2000:'DX',0x4000:'GIU',0x8000:'SX',8:'R1',0x40:'X',0x20:'O',0x80:'Q',4:'L1'};pr=None
    for i in range(220):
        x,z,a,s,t,c=struct.unpack_from('<hhhhHh',r,0xf200+16*i)
        if not any((x,z,a,s,t,c)):continue
        m=''
        if u and (x,z)!=u:m='verso schermo %d passo %d'%(round(math.degrees(math.atan2(x-u[0],z-u[1]))-c*360/4096)%360,math.hypot(x-u[0],z-u[1]))
        q=(x,z,a,s,t,c)
        if q!=pr:print(i*8//(1 if len(sys.argv)<4 else 2),'+'.join(v for k,v in N.items() if t&k) or '-',x,z,'ang',a,'stato',s,'cam',c,m,('mossa %d'%struct.unpack_from('<h',r,0xf20c+16*i)[0]) if len(sys.argv)>3 else '')
        pr=q;u=(x,z)
