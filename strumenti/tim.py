"""TIM PS1 -> (paletta(e), indici/pixel, posizione VRAM)"""
import struct
from PIL import Image
def col(v): return ((v&31)*255//31,(v>>5&31)*255//31,(v>>10&31)*255//31)
def leggi(d,p=0):
    m,f=struct.unpack_from('<II',d,p)
    if m!=16 or f&~0xb or f&7>3: raise ValueError('non TIM')
    q=p+8; cl=None
    if f&8:
        n,x,y,w,h=struct.unpack_from('<IHHHH',d,q)
        if n!=12+w*h*2: raise ValueError('CLUT')
        c=struct.unpack_from('<%dH'%(w*h),d,q+12); cl=dict(x=x,y=y,w=w,h=h,c=c); q+=n
    n,x,y,w,h=struct.unpack_from('<IHHHH',d,q)
    if n<12+w*h*2 or w>1024 or h>512 or not w or not h: raise ValueError('immagine')
    return dict(bpp=[4,8,16,24][f&3],cl=cl,x=x,y=y,w=w,h=h,px=d[q+12:q+12+w*h*2],fine=q+n,pos=q+12)
def immagine(t,riga=0):
    b=t['px']; W=t['w']*{4:4,8:2,16:1,24:1}[t['bpp']]; H=t['h']
    if t['bpp']>=16:
        im=Image.new('RGB',(W,H)); im.putdata([col(v) for v in struct.unpack('<%dH'%(W*H),b[:W*H*2])]); return im
    ix=bytes(v for c in b for v in (c&15,c>>4)) if t['bpp']==4 else b
    im=Image.frombytes('P',(W,H),ix); n=1<<t['bpp']; cl=t['cl']
    if cl:
        c=cl['c'][riga*cl['w']:][:n]; im.putpalette([z for v in c for z in col(v)]+[0]*(768-3*len(c)))
    else: im.putpalette([z for i in range(n) for z in [i*255//(n-1)]*3]+[0]*(768-3*n))
    return im.convert('RGB')
