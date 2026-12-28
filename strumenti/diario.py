"""diario.py <stato.mca> : legge il diario del prototipo dei comandi moderni."""
import sys,os,struct,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import stato
r=stato.ram(sys.argv[1]);print('var',struct.unpack_from('<3I',r,0xf3f0));u=None
N={0x1000:'SU',0x2000:'DX',0x4000:'GIU',0x8000:'SX'}
for i in range(140):
    x,z,a,s,t,c=struct.unpack_from('<hhhhHh',r,0xf400+16*i)
    if not any((x,z,a,s,t,c)):continue
    m=''
    if u and (x,z)!=u:m='verso schermo %d'%(round(math.degrees(math.atan2(x-u[0],z-u[1]))-c*360/4096)%360)
    print(i*8,'+'.join(v for k,v in N.items() if t&k) or '-','x',x,'z',z,'ang',a,'stato',s,'cam',c,m);u=(x,z)
