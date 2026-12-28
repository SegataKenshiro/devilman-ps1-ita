"""costruisci.py ita|eng -> lavoro/disco-<ling>/Devilman <LING>.bin + .cue (traccia 1 modificata, traccia 2 originale)"""
import sys,os,shutil,glob
import testi as X, sottotitoli as T, scrivi as S, grafica as G
ling=sys.argv[1]; MOD=sys.argv[2:]==['moderni']; L=X.L+'lavoro/'; avv=[]
d={c:X.serie(c,ling,avv) for c in(1,2,3)}
d[4]={n:p for n,t in X.leggi(1,ling).items() if (p:=X.pagine(4,n,t,avv))}
t5={n:t for n,t in X.leggi(2,ling).items() if n<=253}|X.leggi(5,ling)
d[5]={n:p for n,t in t5.items() if (p:=X.pagine(5,n,t,avv))}
for a in avv: print(*a)
b,a=T.costruisci(d,ling if MOD else None); x=T.settori(b,a); print({c:len(v) for c,v in d.items()},'alto',len(a),'su',T.PAC-T.ALTO)
assert len(x)//2048<=150
m,_,_=G.tutto(ling); m['SLPS_022.75']=T.exe(open(L+'file/SLPS_022.75','rb').read(),len(x)//2048-4)
if MOD:
    import moderni as M,json; M.applica(m,lambda f:open(L+'file/'+f,'rb').read(),T.ETICHETTE); json.dump({k:v for k,v in T.ETICHETTE.items() if k[0]=='m'},open(L+f'moderni-{ling}.json','w')); json.dump([(x,y) for _,_,_,y,x in M.ganci(T.ETICHETTE)],open(L+f'ganci-{ling}.json','w'))
D=L+f'disco-{ling}{"-moderni"*MOD}/'; os.makedirs(D,exist_ok=True); N=f'Devilman {ling.upper()}'
print('settori cambiati',S.applica(L+'originale/Devil Man (Japan) (Track 1).bin',D+N+'.bin',m,{T.LBA:x}))
os.path.exists(D+'Devilman traccia 2.bin') or os.system(f'cp -c "{L}disco-prova/Devilman traccia 2.bin" "{D}Devilman traccia 2.bin"')
c=open(L+'disco-prova/Devilman prova.cue').read().replace('Devilman prova.bin',N+'.bin'); open(D+N+'.cue','w').write(c)
