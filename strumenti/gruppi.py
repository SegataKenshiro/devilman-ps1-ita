"""Gruppi di pezzi: u16 quanti, u16 0, poi (u,v,dx+128,dy+128,clut,pagina[,w,h]); pagina&0x2000 = 16x16 senza misure"""
import struct,sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image,ImageDraw
def leggi(m,a,pag,mx=14):
    n,z=struct.unpack_from('<HH',m,a)
    if z or not 1<=n<=mx:return None
    p=a+4;o=[]
    for _ in range(n):
        if p+8>len(m):return None
        u,v,x,y,c,t=struct.unpack_from('<4B2H',m,p);p+=8
        if (t&0x1f) not in pag or c<0x3000 or t&0x9e00:return None
        w=h=16
        if not t&0x2000:w,h=struct.unpack_from('<2H',m,p);p+=4
        if not(0<w<=256 and 0<h<=256):return None
        o.append((u,v,x-128,y-128,c,t,w,h))
    return o,p
def trova(m,da,a,pag):
    r=[];q=da
    while q<a:
        g=leggi(m,q,pag)
        if g:r.append((q,g[0],g[1]));q=g[1]
        else:q+=4
    return r
def disegna(g,V,sf=(40,0,60)):
    im=Image.new('RGB',(260,64),sf);px=im.load()
    ys=[z[3] for z in g];y0=min(ys);y1=max(z[3]+z[7] for z in g);im=Image.new('RGB',(262,max(16,min(80,y1-y0))),sf);px=im.load()
    for u,v,x,y,c,t,w,h in g[::-1]:
        bx=(t&15)*64;by=(t>>4&1)*256;cx=(c&63)*16;cy=c>>6
        for j in range(h):
            for i in range(w):
                uu=(u+i)&255;vv=(v+j)&255
                if t>>7&3==1:k=int(V[by+vv,bx+uu//2])>>(uu%2*8)&255
                else:k=int(V[by+vv,bx+uu//4])>>(uu%4*4)&15
                q=int(V[cy,cx+k])
                if q:
                    X=x+128+i;Y=y-y0+j
                    if 0<=X<262 and 0<=Y<im.height:px[X,Y]=((q&31)<<3,(q>>5&31)<<3,(q>>10&31)<<3)
    return im
def foglio(l,V,base,uscita,col=4):
    ims=[(a,disegna(g,V)) for a,g,_ in l];x=y=mh=0;pos=[]
    for a,i in ims:
        if x==col:x=0;y+=mh+13;mh=0
        pos.append((x*268,y));mh=max(mh,i.height);x+=1
    F=Image.new('RGB',(268*col,y+mh+14),(90,0,60));d=ImageDraw.Draw(F)
    for (a,i),(X,Y) in zip(ims,pos):d.text((X,Y),'%x'%(base+a),fill=(255,255,0));F.paste(i,(X,Y+12))
    F.save(uscita);print(uscita,F.size,len(l))
