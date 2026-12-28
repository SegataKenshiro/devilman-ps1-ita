"""verifica_unica.py : simula le letture del disco unico (routine del programma lette dal disco) e le confronta coi dischi separati gia' provati e con l'originale."""
import struct,json,disco,settore,sottotitoli as T
L=T.QUI+'/../lavoro/'; o=disco.apri(L+'originale/Devil Man (Japan) (Track 1).bin'); u=disco.apri(L+'disco-unico/Devilman.bin'); V={'ita':disco.apri(L+'disco-ita-moderni/Devilman ITA.bin'),'eng':disco.apri(L+'disco-eng-moderni/Devilman ENG.bin')}
S=disco.sett; el={p:(l,(n+2047)//2048) for l,n,p in disco.elenco(o)}; assert disco.elenco(o)==disco.elenco(u) and len(o)==len(u)==184702560
le=json.load(open(L+'unica.json'))['exe']; x=disco.leggi(u,el['SLPS_022.75'][0],423936)[0x800:]; p=le['lingua']+4-0x80010000; tab=[]
while (a:=struct.unpack_from('<I',x,p)[0]): tab.append((a,)+struct.unpack_from('<2H',x,p+4)); p+=8
print('tabella',tab)
def m(s,l):
    if l=='ita':
        for a,k,z in tab:
            if a<=s<a+k: return 64470+z+s-a
    return s
for l in V:   # file: devono essere quelli dei dischi separati, salvo agganci (spostati) e posizioni del menu
    for p,(a,k) in el.items():
        if p=='SOUND/SSTDEVT.B': continue
        d=[s-a for s in range(a,a+k) if S(u,m(s,l))!=S(V[l],s)]
        if d:
            q=[(i*2048+j) for i in d for j in range(2048) if S(u,m(a+i,l))[j]!=S(V[l],a+i)[j]]; print(l,p,'settori diversi',d,'byte',len(q),[hex(v) for v in q[:40]])
W=lambda t,i:struct.unpack_from('<2I',x,t-0x80010000+8*i); s=el['SOUND/SSTDEVT.B'][0]; sp=0
for i in range(279):
    h,c=W(0x800698c8,i); g=s-8867 if 64470<=s<64470+1043 else s; sp+=g!=s
    for j in range(h+c): assert u[(g+j)*2352+16:(g+j)*2352+2352]==o[(s+j)*2352+16:(s+j)*2352+2352],(i,j)
    s+=h+c
print('voci TV giuste 279, lette altrove',sp)
z=[s for s in range(len(o)//2352) if o[s*2352:(s+1)*2352]!=u[s*2352:(s+1)*2352]]; assert all(settore.ripara(u[s*2352:(s+1)*2352])==u[s*2352:(s+1)*2352] for s in z); print('settori cambiati',len(z),'EDC/ECC ok')
