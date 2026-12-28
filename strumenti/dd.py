"""dd.py <stato> <da> [<a>] ... : disassembla intervalli di RAM da uno stato salvato"""
import sys,os,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import stato,mips_dis
r=stato.ram(sys.argv[1]);v=[int(x,16) for x in sys.argv[2:]]
for a,b in zip(v[::2],v[1::2]):
    for x in range(a,b,4):print('%08x %s'%(x,mips_dis.dis(struct.unpack_from('<I',r,x&0x1fffff)[0],x)))
    print('----')
