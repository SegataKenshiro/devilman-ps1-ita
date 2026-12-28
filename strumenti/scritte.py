"""Strumenti per ridisegnare le TIM: pulire il testo giapponese, scrivere, rimettere nella TIM con la sua tavolozza."""
import sys,os,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lz, tim
from PIL import Image,ImageDraw,ImageFont
QUI=os.path.dirname(os.path.abspath(__file__))
def font(n,c): return ImageFont.truetype(f'{QUI}/font/{n}.ttf',c)
def rimetti(o,t,im,riga=0):
    """im RGB -> pixel della TIM; i pixel non cambiati conservano l'indice originale"""
    vecchia=np.array(tim.immagine(t,riga)).astype(int); nuova=np.array(im.convert('RGB')).astype(int)
    c=t['cl']['c'][riga*t['cl']['w']:][:1<<t['bpp']]; pal=np.array([tim.col(v) for v in c]); val=np.array([1 if (v or i==0) else 0 for i,v in enumerate(c)])
    b=np.frombuffer(t['px'],np.uint8); H=t['h']
    ix=(np.stack([b&15,b>>4],1).ravel() if t['bpp']==4 else b.copy()).reshape(H,-1).astype(int)
    for i,v in enumerate(c):
        if v==0 and (ix==i).mean()>.05: val[i]=1   # il nero trasparente e' gia' lo sfondo dell'immagine: si puo' usare
    camb=(vecchia!=nuova).any(2); q=nuova[camb]
    if len(q):
        d=((q[:,None,:]-pal[None])**2).sum(2)+(1-val)*10**7; ix[camb]=d.argmin(1)
    p=ix.ravel().astype(np.uint8); p=(p[0::2]|p[1::2]<<4).astype(np.uint8) if t['bpp']==4 else p
    r=bytearray(o); r[t['pos']:t['pos']+len(p)]=p.tobytes(); return bytes(r)
def pulisci(a,masch,giri=400):
    """riempie la maschera per diffusione dai bordi, con la grana dello sfondo intorno"""
    a=a.astype(float); m=masch; b=a.copy(); b[m]=a[~m].mean(0)
    for _ in range(giri):
        p=np.pad(b,((1,1),(1,1),(0,0)),'edge'); s=(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4; b[m]=s[m]
    p=np.pad(a,((1,1),(1,1),(0,0)),'edge'); g=(a-(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4)[...,0]
    va=~m & ~np.pad(m,1)[2:,1:-1] & ~np.pad(m,1)[:-2,1:-1]; r=np.random.default_rng(1).choice(g[va],m.sum())
    b[m]+=np.clip(r,-14,14)[:,None]; return np.clip(b,0,255).astype(np.uint8)
def dilata(m,n):
    for _ in range(n):
        p=np.pad(m,1); m=p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
    return m
def scrivi(im,righe,f,passo,y,x=None,col=(255,255,255),cx=None):
    d=ImageDraw.Draw(im)
    for r in righe:
        w=d.textlength(r,font=f); d.text((x if x is not None else round(cx-w/2),y),r,font=f,fill=col); y+=passo
    return im
def blocco(dati,off,o):
    """ricomprime e rimette al suo posto; fallisce se non sta nei settori che aveva"""
    v,fi=lz.apri(dati,off); posto=(fi+2047)//2048*2048-off; c=lz.chiudi(o); assert lz.apri(c)[0]==o
    assert len(c)<=posto,(hex(off),len(c),posto); dati[off:off+posto]=c.ljust(posto,b'\0'); return len(c),posto
