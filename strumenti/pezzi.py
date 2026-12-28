"""pezzi.py <mca> [tpage-esadecimale] : elenca i pezzi disegnati (lista grafica del fotogramma): indirizzo, x,y, w,h, u,v, clut, pagina"""
import sys,os,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stato
def pezzi(m):
    s1=0x9a5b8;out=[];rd=lambda a:struct.unpack_from('<I',m,a&0x1fffff)[0]
    for i in(0,1):
        p=rd(s1+16+i*20+16)&0x1fffff;tp=0;n=0;o=[]
        while p!=0x1fffff and n<40000:
            t=rd(p);l=t>>24;w=[rd(p+4+4*k) for k in range(l)];k=0;n+=1
            while k<l:
                c=w[k]>>24
                if c==0xe1:tp=w[k]&0x1ff;k+=1
                elif 0x64<=c<=0x67 and k+3<l:
                    x,y=struct.unpack('<hh',struct.pack('<I',w[k+1]));o.append((0x80000000|p,'S',x,y,w[k+3]&0xffff,w[k+3]>>16,w[k+2]&255,w[k+2]>>8&255,w[k+2]>>16,tp));k+=4
                elif c&0xfc in(0x2c,) and k+8<l:
                    xy=[struct.unpack('<hh',struct.pack('<I',w[k+1+2*j])) for j in range(4)];uv=[(w[k+2+2*j]&255,w[k+2+2*j]>>8&255) for j in range(4)]
                    o.append((0x80000000|p,'Q',xy[0][0],xy[0][1],xy[3][0]-xy[0][0],xy[3][1]-xy[0][1],uv[0][0],uv[0][1],w[k+2]>>16,w[k+4]>>16&0x1ff,uv[3]));k+=9
                else:break
            p=t&0xffffff
            if p==0xffffff:break
            p&=0x1fffff
        out.append(o)
    return out
if __name__=='__main__':
    m=stato.ram(sys.argv[1]);f=int(sys.argv[2],16) if len(sys.argv)>2 else None
    for i,o in enumerate(pezzi(m)):
        print('lista',i,len(o))
        for z in o:
            if f is None or z[9]&0x1f==f:print(hex(z[0]),z[1:8],'clut',hex(z[8]),'tp',hex(z[9]),*z[10:])
