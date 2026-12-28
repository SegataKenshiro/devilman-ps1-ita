"""xref.py <ram> <indirizzo hex>...: chi costruisce/usa un indirizzo (lui+lo, gp non gestito) e chi lo chiama"""
import sys,struct
m=open(sys.argv[1],'rb').read();N=len(m)//4;W=struct.unpack('<%dI'%N,m);T=[int(x,16) for x in sys.argv[2:]]
for t in T:
    r=[];j=0x0c000000|(t>>2&0x3ffffff)
    for k,w in enumerate(W):
        if w==j:r.append('jal@%08x'%(0x80000000+k*4))
        elif w==t:r.append('dato@%08x'%(0x80000000+k*4))
        elif w>>26==15 and abs(((w&0xffff)<<16)-t)<0x10000:
            g=w>>16&31
            for q in range(1,12):
                x=W[k+q] if k+q<N else 0;i=x&0xffff;i=i-65536 if i>32767 else i
                if x>>26>=8 and x>>26!=15 and (x>>21&31)==g and ((w&0xffff)<<16)+(i if x>>26!=13 else x&0xffff)==t:r.append('%s@%08x'%({9:'addiu'}.get(x>>26,'mem%d'%(x>>26)),0x80000000+(k+q)*4));break
    print('%08x'%t,r[:40])
