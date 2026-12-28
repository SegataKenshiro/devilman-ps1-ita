"""Legge testo/voci<cap>-<lingua>.txt e calcola i tempi delle pagine dall'audio: i cambi pagina scritti a mano (|sec|) o in proporzione al testo vengono agganciati alla pausa piu' vicina."""
import os,re,sys,wave,functools; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, sottotitoli as T
L=T.QUI+'/../'; NOMI={1:'SSTAKR',2:'SSTDEV',3:'SSTSLN',4:'SSTAKRT',5:'SSTDEVT'}
@functools.lru_cache(None)
def suono(s,n):
    f=L+f'lavoro/voci/wav/{NOMI[s]}_{n:03d}.wav'
    if not os.path.exists(f): return None
    w=wave.open(f); r=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float); k=r//50; a=a[:len(a)//k*k].reshape(-1,k)
    e=np.sqrt((a**2).mean(1)); v=e>max(150,e.max()*0.06); q=np.where(v)[0]
    if not len(q): return len(e)/50,0,len(e)/50,[]
    p=[];i=q[0]
    for j in q[1:]:
        if j-i>8: p.append((i/50+.02,j/50))      # pause oltre 0,16 s
        i=j
    return len(e)/50,q[0]/50,(q[-1]+1)/50,p
def leggi(cap,ling):
    d={}
    for l in open(L+f'testo/voci{cap}-{ling}.txt',encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        n,t=l.split(' ',1); assert int(n) not in d,l; d[int(n)]=t
    return d
def pagine(s,n,testo,avv):
    x=suono(s,n)
    if x is None: avv.append((s,n,'voce inesistente')); return []
    dur,ini,fin,pau=x; m=re.match(r'\|([\d.]+)\|',testo); pezzi=re.split(r'\s*\|(?:([\d.]+)\|)?\s*',testo)
    t=[pezzi[0]]; b=[]
    for i in range(1,len(pezzi),2): b.append(float(pezzi[i]) if pezzi[i] else None); t.append(pezzi[i+1])
    if not t[0]: t=t[1:]; ini=b.pop(0)
    tot=sum(len(q)+4 for q in t); som=0; tag=[ini]
    for i,q in enumerate(t[:-1]):
        som+=len(q)+4; g=b[i] if b[i] is not None else ini+(fin-ini)*som/tot
        v=[(abs(pb-g)-min(pb-pa,.8),pb) for pa,pb in pau if abs(pb-g)<(1.0 if b[i] is not None else 1.8) and pb>tag[-1]+.6]
        tag.append(min(v)[1] if v else g)
    tag[0]=max(0,tag[0]-.1); r=[]
    for i,q in enumerate(t):
        p=T.impagina(q)
        if p is None: avv.append((s,n,'non sta in due righe',q)); continue
        a=tag[i]; z=tag[i+1]-.05 if i+1<len(t) else max(fin+.35,min(a+.5+len(q)/16,fin+1.4)); r.append((a,z,p)); v=len(q)/(z-a)
        if v>21: avv.append((s,n,f'{v:.0f} caratteri/s',f'{z-a:.1f}s',q))
        if not a<z: avv.append((s,n,'tempi',a,z))
    return r
def serie(s,ling,avv,cap=None,mappa=None):
    return {n:p for n,t in leggi(cap or s,ling).items() if (p:=pagine(s,mappa(n) if mappa else n,t,avv))}
if __name__=='__main__':
    ling=sys.argv[1]; avv=[]; d={}
    for c in(1,2,3): d[c]=serie(c,ling,avv)
    for a in avv: print(*a)
    b,a=T.costruisci(d); print({c:len(v) for c,v in d.items()},'byte',len(a),'su',T.PAC-T.ALTO)
