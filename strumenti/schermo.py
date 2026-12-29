"""schermo.py <mca> <png>: l'immagine mostrata, dalla memoria video, alla risoluzione vera (senza filtri)"""
import sys,os,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stato,numpy as np
from PIL import Image
def schermo(f):
    g=stato.leggi(f)['GPU'];n=lambda k:int.from_bytes(g[k],'little')
    v=np.frombuffer(g['&GPURAM[0][0]'],'<u2').reshape(512,1024)
    m=n('DisplayMode');W=368 if m&64 else (256,320,512,640)[m&3]
    x,y=n('DisplayFB_XStart'),n('DisplayFB_YStart');a,b=n('VertStart'),n('VertEnd');H=(b-a)*(2 if m&0x24==0x24 else 1)
    ys=(np.arange(H)+y)%512
    if m&16:
        r=np.frombuffer(np.take(v,ys,0).tobytes(),np.uint8).reshape(H,2048);c=(x*2+np.arange(W*3))%2048;i=r[:,c].reshape(H,W,3)
    else:
        p=v[ys][:,(x+np.arange(W))%1024];i=np.stack([p&31,p>>5&31,p>>10&31],2).astype(np.uint8);i=(i<<3|i>>2)
    return Image.fromarray(i.copy()),(W,H,m,x,y,n('DisplayOff') if 'DisplayOff' in g else None)
if __name__=='__main__': im,k=schermo(sys.argv[1]);print(k);im.save(sys.argv[2])
