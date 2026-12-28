"""vram.py <uscita.png> <mca>...: mostra la VRAM (16 bpp) e in ultimo la mappa delle celle 16x16 mai usate (nere=vuote) in tutti gli stati"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stato,numpy as np
from PIL import Image
v=[]
for f in sys.argv[2:]:
    b=stato.leggi(f)['GPU']['&GPURAM[0][0]'];v.append(np.frombuffer(b,'<u2').reshape(512,1024))
def rgb(a):return np.stack([(a&31)<<3,(a>>5&31)<<3,(a>>10&31)<<3],2).astype(np.uint8)
u=np.zeros((512,1024),bool)
for a in v:u|=a!=0
ims=[rgb(a) for a in v]+[np.repeat((u*255).astype(np.uint8)[...,None],3,2)]
Image.fromarray(np.concatenate(ims,0)).save(sys.argv[1])
c=u.reshape(32,16,64,16).any((1,3))
for r in range(32):print('%3d '%(r*16),''.join('#' if x else '.' for x in c[r]))
