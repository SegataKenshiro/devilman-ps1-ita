"""unica.py -> lavoro/disco-unico/Devilman.bin + .cue : inglese di partenza, italiano e comandi moderni scelti nel menu Option.
La seconda lingua sta al posto di 28 voci della versione TV (SSTDEVT, 1043 settori) identiche byte per byte a quelle di SSTDEV: il gioco le legge da li'.
Ogni lettura passa da 0x800468a4 (settore -> posizione): se la lingua e' l'italiano, i file tradotti vengono presi dalla zona recuperata.
Memoria: codice comune 0x801F3000-0x801F4800, testi della lingua 0x801F4800-0x801FC800 (16 settori), resto come sottotitoli.py."""
import re,sys,os,struct,json
import testi as X, sottotitoli as T, scrivi as S, grafica as G, moderni as M, disco, settore
from mipsasm import Asm
L=X.L+'lavoro/'; ORIG=L+'originale/Devil Man (Japan) (Track 1).bin'
ALTO,TESTI=T.ALTO,0x801F4800; NC,NT=3,16; LB,LC,LE=T.LBA,T.LBA+4,T.LBA+7; LI=LE+NT
ZONA,NZONA,SCARTO=64470,1043,8867            # voci TV doppie: ZONA..ZONA+NZONA = le stesse, SCARTO settori prima
RIGA=23; YMOV=143                            # menu Option: sette righe invece di cinque
def dati_testi(ling):
    avv=[]; d={c:X.serie(c,ling,avv) for c in(1,2,3)}
    d[4]={n:p for n,t in X.leggi(1,ling).items() if (p:=X.pagine(4,n,t,avv))}
    t5={n:t for n,t in X.leggi(2,ling).items() if n<=253}|X.leggi(5,ling)
    d[5]={n:p for n,t in t5.items() if (p:=X.pagine(5,n,t,avv))}
    q=TESTI+40; tav={}; te=b''
    for k in range(1,6): n=max(d[k])+1; tav[k]=[0]*n; te+=struct.pack('<2I',q,n); q+=2*n
    dati=bytearray(); visti={}
    for k in range(1,6):
        for v,pg in sorted(d[k].items()):
            r=bytearray()
            for i,f,t in pg:
                i,f=round(i*60/T.UN),max(round(i*60/T.UN)+1,round(f*60/T.UN)); assert f<255; r+=bytes([i,f])+T._codifica(t)+b'\0'
            r=bytes(r+b'\xff')
            if r not in visti: visti[r]=q+len(dati); dati+=r
            tav[k][v]=visti[r]-0x801F0000
    b=te+b''.join(struct.pack('<%dH'%len(tav[k]),*tav[k]) for k in range(1,6))+dati; assert len(b)<=NT*2048,(ling,len(b)); print(ling,'testi',len(b),'su',NT*2048); return b.ljust(NT*2048,b'\0')
EXE='''
avvio: addiu sp,sp,-24
 sw ra,16(sp)
 sw a0,20(sp)
 la a0,tab
 jal leggi
 nop
 lw a0,20(sp)
 lw ra,16(sp)
 j 0x80017458
 addiu sp,sp,24
leggi: addiu sp,sp,-48      ; a0 = elenco (settore, memoria, quanti), finisce con 0
 sw ra,40(sp)
 sw s0,32(sp)
 move s0,a0
giro: lw a0,0(s0)
 addiu a1,sp,16
 beqz a0,fine
 nop
 jal 0x800468a4
 nop
 addiu a0,zero,2
 addiu a1,sp,16
 jal 0x800429c0
 move a2,zero
 addiu t0,zero,1
 bne v0,t0,giro
 move a0,zero
 jal 0x80042958
 move a1,zero
 addiu t0,zero,2
 bne v0,t0,giro
 nop
 lw a0,8(s0)
 lw a1,4(s0)
 jal 0x80045604
 addiu a2,zero,128
 beqz v0,giro
 move a0,zero
 jal 0x800457a0
 move a1,zero
 bnez v0,giro
 nop
 b giro
 addiu s0,s0,12
fine: lw ra,40(sp)
 lw s0,32(sp)
 jr ra
 addiu sp,sp,48
; settore -> posizione: con l'italiano i file tradotti stanno nella zona recuperata
mappa: la v1,lingua
 lw v0,0(v1)
 addiu v1,v1,4
 beqz v0,mfin
 nop
mgiro: lw a2,0(v1)
 lhu a3,4(v1)
 beqz a2,mfin
 subu a2,a0,a2
 sltu t0,a2,a3
 lhu a3,6(v1)
 beqz t0,mgiro
 addiu v1,v1,8
 addu a0,a2,a3
 ori t0,zero,ZONA
 addu a0,a0,t0
mfin: lui v1,0x1b4e
 j 0x800468ac
 ori v1,v1,0x81b5
; programmi (PROG/*.BIN): il gioco usa la posizione dell'indice senza passare da 0x800468a4
prog: addiu sp,sp,-40
 sw ra,32(sp)
 sw a2,28(sp)
 jal 0x800469a8
 move a0,a1
 move a0,v0
 jal 0x800468a4
 addiu a1,sp,16
 addiu a0,zero,2
 addiu a1,sp,16
 jal 0x800429c0
 lw a2,28(sp)
 lw ra,32(sp)
 nop
 jr ra
 addiu sp,sp,40
tab: .word %d,%d,4,%d,%d,%d,%d,%d,%d,0
modo: .word 0                ; qui e non nel codice comune, che si rilegge a ogni ritorno al titolo
lingua: .word 0
'''%(LB,T.BASSO,LC,ALTO,NC,LE,TESTI,NT)
# ---- menu Option: righe finte fra "Controller Descriptions" (3) ed "Exit" (4). mvirt: 0 nessuna, 1 movimento, 2 lingua
MENU='''
mvirt: .word 0
mcol2: .word 0x65ffffff
mpasso: .word 15
; al posto di "lhu v0,tasti premuti": a1 menu, s1 croce con ripetizione
mfiltro: lui t0,0x8007
 lhu v0,0x6ac0(t0)
 la t9,mvirt
 lw t1,0(t9)
 lw t2,1560(a1)
 bnez t1,mfv
 andi t3,s1,0x5000
 addiu t4,zero,3
 bne t2,t4,mf4
 andi t5,s1,0x4000
 beqz t5,mfesci
 addiu t6,zero,1
 b mfentra
 nop
mf4: addiu t4,zero,4
 bne t2,t4,mfesci
 andi t5,s1,0x1000
 beqz t5,mfesci
 addiu t6,zero,2
 addiu t7,zero,32         ; Exit si spegne
 sb t7,1532(a1)
 sb t7,1533(a1)
 sb t7,1534(a1)
 addiu t4,zero,3
 sw t4,1560(a1)
mfentra: sw t6,0(t9)
mfacceso: sw zero,12(a1)
 lui t5,0x800b
 addiu t4,zero,128
 sw t4,29992(t5)
mfsuono: andi s1,s1,0xfff
 addiu sp,sp,-32
 sw ra,16(sp)
 sw a1,20(sp)
 sw v0,24(sp)
 move a0,zero
 addiu a1,zero,120
 jal 0x800171cc
 addiu a2,zero,120
 lw ra,16(sp)
 lw a1,20(sp)
 lw v0,24(sp)
 jr ra
 addiu sp,sp,32
mfv: andi t5,v0,0x40        ; X: il gioco va su Exit
 bnez t5,mfvia
 andi t5,s1,0x1000
 bnez t5,mfentra
 addiu t6,t1,-1
 beqz t3,mfcambia
 addiu t4,zero,2
 bne t1,t4,mfentra
 addiu t6,t1,1
mfvia: jr ra                ; dalla lingua in giu': il gioco passa da 3 a 4
 sw zero,0(t9)
mfcambia: andi t5,s1,0xa000
 andi t6,v0,0x20
 or t5,t5,t6
 beqz t5,mfesci
 addiu t4,zero,1
 bne t1,t4,mfling
 la0
 lw t6,0(t5)
 nop
 xori t6,t6,1
 b mfacceso
 sw t6,0(t5)
mfling: addiu sp,sp,-32
 sw ra,16(sp)
 sw a1,20(sp)
 sw v0,24(sp)
 jal mfsuono
 nop
 lw t1,24(a1)             ; le pagine dei comandi si ricaricano quando servono
 addiu t2,zero,-5
 and t1,t1,t2
 sw t1,24(a1)
 la t0,LINGUA
 lw t1,0(t0)
 nop
 xori t1,t1,1
 sw t1,0(t0)
 la a0,mtabo
 jal LEGGI
 nop
 lw ra,16(sp)
 lw a1,20(sp)
 lw v0,24(sp)
 addiu sp,sp,32
 b mfacceso2
 nop
mfacceso2: sw zero,12(a1)
 lui t5,0x800b
 addiu t4,zero,128
 sw t4,29992(t5)
 andi s1,s1,0xfff
mfesci: jr ra
 nop
mtabo: .word 32005,0x800b5800,2
mtabt: .word %d,%d,%d,0
; ogni fotogramma del menu, dopo il gioco: colori delle due righe; ritorna i tasti premuti
mmenu: la t9,mvar
 addiu t3,zero,3
 sw t3,4(t9)
 lui t0,0x8007
 lhu v0,0x6ac0(t0)
 lw t1,0x6b18(t0)
 la t8,mvirt
 lw t2,0(t8)
 li t5,0x64202020
 sw t5,12(t9)
 beqz t2,mmfine
 sw t5,4(t8)
 addiu t3,zero,32          ; la riga 3 non lampeggia
 sb t3,1452(t1)
 sb t3,1453(t1)
 sb t3,1454(t1)
 lui t4,0x800b
 lbu t4,29992(t4)
 lui t6,0x6400
 or t6,t6,t4
 sll t4,t4,8
 or t6,t6,t4
 sll t4,t4,8
 or t6,t6,t4
 addiu t3,zero,1
 bne t2,t3,mmling
 andi v0,v0,0xffdf         ; O non apre le pagine dei comandi
 b mmfine
 sw t6,12(t9)
mmling: sw t6,4(t8)
mmfine: jr ra
 nop
; voci TV doppie: si leggono da quelle uguali del capitolo 2 (s0 = primo settore della voce)
vocetv: ori t0,zero,ZONA
 subu t0,s0,t0
 sltiu t0,t0,NZONA
 beqz t0,vfin
 nop
 addiu s0,s0,-SCARTO
vfin: j 0x800468a4
 move a0,s0
; ---- memory card: bit 3 comandi, bit 4 lingua, bit 5 = lingua registrata
msalva: la t9,MODO
 lw t0,0(t9)
 lw t1,92(s0)
 sll t0,t0,3
 or t1,t1,t0
 la t9,LINGUA
 lw t0,0(t9)
 ori t1,t1,0x20
 sll t0,t0,4
 or t1,t1,t0
 j 0x8005ec94
 sw t1,92(s0)
mcarica: lw t5,92(t2)
 la t9,MODO
 srl t6,t5,3
 andi t6,t6,1
 sw t6,0(t9)
 andi t6,t5,0x20
 beqz t6,mcfine
 srl t5,t5,4
 andi t5,t5,1
 la t9,LINGUA
 lw t6,0(t9)
 nop
 beq t5,t6,mcfine
 nop
 sw t5,0(t9)
 addiu sp,sp,-64
 sw ra,16(sp)
 sw t0,20(sp)
 sw t1,24(sp)
 sw t2,28(sp)
 sw t3,32(sp)
 sw t4,36(sp)
 sw a1,40(sp)
 sw a2,44(sp)
 sw a3,48(sp)
 la a0,mtabt
 jal LEGGI
 nop
 lw ra,16(sp)
 lw t0,20(sp)
 lw t1,24(sp)
 lw t2,28(sp)
 lw t3,32(sp)
 lw t4,36(sp)
 lw a1,40(sp)
 lw a2,44(sp)
 lw a3,48(sp)
 addiu sp,sp,64
mcfine: lui a0,0x8007
 lw v1,27384(a0)
 j 0x801d1c84
 nop
'''.replace(' la0\n',' nop\n la t5,MODO\n')%(LE,TESTI,NT)
VOCI=dict(eng=('Movement',('Classic','Modern'),'Language','English'),ita=('Movimento',('Classico','Moderno'),'Lingua','Italiano'))
def riga(a,b,w=212):
    n=round((w-T.larga(a)-T.larga(b))/4); return a+' '*n+b+' '*5     # gli spazi in fondo spostano la riga a sinistra, in colonna con le altre
def programma():
    """-> (exe con gli agganci, codice comune, etichette)"""
    n=lambda s:s.replace('NZONA',str(NZONA)).replace('ZONA',str(ZONA)).replace('SCARTO',str(SCARTO)); d=bytearray(open(L+'file/SLPS_022.75','rb').read()); o=lambda x:x-0x80010000+0x800
    return n,d,o
def costruisci():
    n,exe,o=programma(); file={}; alt=[]
    mi,_,_=G.tutto('ita'); me,_,_=G.tutto('eng'); ti,te=dati_testi('ita'),dati_testi('eng')
    # tabella della seconda lingua: (settore, quanti, posizione nella zona)
    m=disco.apri(ORIG); el={p:(l,k) for l,k,p in disco.elenco(m)}; tab=[]; q=0
    for p,sal in(('HDATA/HENDTEX.BIN',0),('HDATA/HOPNTEX.BIN',0),('TDATA/EVEGRA.BIN',366),('TDATA/EVEMES.BIN',0),('PROG/AKRPRG.BIN',0),('PROG/ENDPRG.BIN',0),('PROG/OPNPRG.BIN',0)):
        assert mi[p][:sal*2048]==me[p][:sal*2048]; k=(el[p][1]+2047)//2048-sal; tab.append((el[p][0]+sal,k,q,p,sal)); q+=k
    assert set(mi)==set(me)=={t[3] for t in tab} and q<=NZONA,(set(mi)^{t[3] for t in tab},q)
    tab.append((LE,NT,q,None,0)); q+=NT; assert q<=NZONA; print('seconda lingua',q,'settori su',NZONA)
    e=Asm(T.CAR); e.add(n(EXE)); e.add(''.join(f' .word {a}\n .half {k},{z}\n' for a,k,z,_,_ in tab)+' .word 0'); ce=e.build(); print('exe',len(ce),'su 460'); assert len(ce)<=460
    exe[o(T.CAR):o(T.CAR)+len(ce)]=ce; le=e.labels
    def metti(i,v,w): assert struct.unpack_from('<I',exe,o(i))[0]==v,(hex(i)); struct.pack_into('<I',exe,o(i),w)
    metti(0x80016770,M.J(3,0x80017458),M.J(3,le['avvio'])); metti(0x80011f0c,M.J(3,0x80047fb4),M.J(3,ALTO))
    metti(0x800468a4,0x3c031b4e,M.J(2,le['mappa'])); metti(0x80013298,M.J(3,0x800429c0),M.J(3,le['prog']))
    # codice comune
    c=T.CODICE; mod=M.CODICE; mod=mod[:mod.index('; ---- schermata Option')]+n(MENU).replace('LINGUA',hex(le['lingua'])).replace('MODO',hex(le['modo'])).replace('LEGGI',hex(le['leggi'])); vecchio=M.CODICE; M.CODICE=mod
    try: c=M.trasforma(c)
    finally: M.CODICE=vecchio
    def r(a,b,k=1):
        nonlocal c; assert c.count(a)==k,(a,c.count(a)); c=c.replace(a,b)
    r(': la t0,mvar\n lw t0,0(t0)\n',f': la t0,{le["modo"]:#x}\n lw t0,0(t0)\n',4)
    r('mpronto: la t9,mvar\n lw t1,0(t9)\n',f'mpronto: la t9,{le["modo"]:#x}\n lw t1,0(t9)\n la t9,mvar\n')
    assert not re.search(r'mvar\n[^\n]* 0\(t',c)
    r(' la t7,serie\n',f' li t7,{TESTI:#x}\n')
    r(f' addiu t2,zero,{M.Y}\n',f' addiu t2,zero,{YMOV+RIGA}\n la t8,mvirt\n addiu t3,zero,{RIGA}\n sw t3,8(t8)\n')
    r(' la t0,mtesto0\n beqz t1,disegna\n nop\n la t0,mtesto1\n b disegna\n nop\n',f' la t3,{le["lingua"]:#x}\n lw t3,0(t3)\n la t0,mtesti\n sll t3,t3,1\n addu t1,t1,t3\n sll t1,t1,1\n addu t0,t0,t1\n lhu t0,0(t0)\n lui t1,0x801f\n b disegna\n addu t0,t0,t1\n')
    r(' sw zero,8(t9)\n lw t0,4(s1)\n',' sw zero,8(t9)\n la t8,mvirt\n sw t1,4(t8)\n addiu t3,zero,PASSO\n sw t3,8(t8)\n lw t0,4(s1)\n')
    r(' addiu t4,t4,-PASSO\n b conta\n nop\n',' la t6,mpasso\n lw t6,0(t6)\n b conta\n subu t4,t4,t6\n')
    r(' bne t5,t6,glifo\n nop\n b riga\n addiu t4,t4,PASSO\n',' bne t5,t6,glifo\n nop\n la t6,mcol2           ; seconda riga: suo colore\n lw a0,0(t6)\n lw t6,4(t6)\n la t5,mvar\n sw a0,12(t5)\n b riga\n addu t4,t4,t6\n')
    a=Asm(ALTO); a.add(c.replace('PASSO',str(T.PASSO)).replace('PACT+5700',hex(T.PACT+5700)).replace('PACT',hex(T.PACT)).replace('DY',str(T.DY)).replace('PAC',hex(T.PAC)).replace('ALT',str(T.ALT)))
    st=[riga(v[0],v[1][i])+'\n'+riga(v[2],v[3]) for v in(VOCI['eng'],VOCI['ita']) for i in(0,1)]
    a.add('.align 2\nclut: .half '+','.join(map(str,[0]+[0x8000|(lambda v:v|v<<5|v<<10)(round(k/14*30)) for k in range(15)])))
    gl=[(0,0,0,0)]*2+[(0,0,0,4)]+[(x,y,w|(max(0,-l)&3)<<6,adv) for x,y,w,adv,l in T.TAB]; a.add('glifi: .byte '+','.join(str(v) for g in gl for v in g)+'\n.align 2')
    nt={int(k):bytes([int(z)+6,T.larga(t)])+T._codifica(t)+b'\0' for k,z,t in (w.rstrip('\n').split('|') for w in open(T.QUI+'/../testo/nomi-titoli.txt',encoding='utf8') if w[0]!='#')}
    a.add('mtesti: .half '+','.join(f'mt{i}-0x801f0000' for i in range(4))+'\nnomi: .half '+','.join(f'no{i}-0x801f0000' if i in nt else '0' for i in range(137)))
    a.add('\n'.join(f'mt{i}: .byte '+','.join(map(str,T._codifica(t)+b'\0')) for i,t in enumerate(st))+'\n'+'\n'.join(f'no{i}: .byte '+','.join(map(str,z)) for i,z in nt.items()))
    et=[q for op,q in a._parse() if op=='label']; assert len(et)==len(set(et)),[q for q in et if et.count(q)>1]
    comune=a.build(); metti(0x80018800,M.J(3,0x800468a4),M.J(3,a.labels['vocetv'])); print('codice comune',len(comune),'su',NC*2048); assert len(comune)<=NC*2048; la=a.labels
    # programmi: comandi moderni + righe del menu, in tutte e due le lingue
    leggi=lambda f:open(L+'file/'+f,'rb').read(); extra={}
    for mm in(mi,me):
        M.applica(mm,leggi,la); d=bytearray(mm['PROG/OPNPRG.BIN'])
        for p,v,w in((0x2f9c,0x3c028007,M.J(3,la['mfiltro'])),(0x2fa0,0x94426ac0,0)): assert struct.unpack_from('<I',d,p)[0]==v; struct.pack_into('<I',d,p,w)
        for p,i in((0x67e8,0),(0x67f0,1),(0x67f8,2),(0x6800,3),(0x6808,6),(0x6840,0),(0x6848,1),(0x6850,2),(0x6860,0),(0x6868,0),(0x6870,1),(0x6878,1),(0x6880,2),(0x6888,2)):
            v=struct.unpack_from('<i',d,p)[0]; assert v==-52+32*min(i,4),(hex(p),v); struct.pack_into('<i',d,p,-60+RIGA*i)
        mm['PROG/OPNPRG.BIN']=bytes(d)
    for f in set(mi)-{t[3] for t in tab}: assert mi[f]==me[f],f   # DEVILPRG e MCDPRG: comuni
    me['SLPS_022.75']=bytes(exe)
    D=L+'disco-unico/'; os.makedirs(D,exist_ok=True); B=D+'Devilman.bin'
    k=S.applica(ORIG,B,me,{LB:(T.FONT[:,0::2]|T.FONT[:,1::2]<<4).astype('u1').tobytes(),LC:comune.ljust(NC*2048,b'\0'),LE:te})
    with open(B,'r+b') as f:
        for a0,kk,z,p,sal in tab:
            d=(ti if p is None else mi[p][sal*2048:]).ljust(kk*2048,b'\0')
            for i in range(kk):
                l=ZONA+z+i; s=bytearray(m[l*2352:(l+1)*2352]); assert s[18]==8; s[24:2072]=d[i*2048:(i+1)*2048]; f.seek(l*2352); f.write(settore.ripara(s)); k+=1
    print('settori scritti',k)
    os.path.exists(D+'Devilman traccia 2.bin') or os.system(f'cp -c "{L}disco-prova/Devilman traccia 2.bin" "{D}Devilman traccia 2.bin"')
    open(D+'Devilman.cue','w').write(open(L+'disco-prova/Devilman prova.cue').read().replace('Devilman prova.bin','Devilman.bin'))
    json.dump(dict(comune=la,exe=le),open(L+'unica.json','w')); json.dump([(x,y) for _,_,_,y,x in M.ganci(la)],open(L+'ganci-unica.json','w'))
if __name__=='__main__':
    if os.environ.get('PYTHONHASHSEED')!='0': os.environ['PYTHONHASHSEED']='0'; os.execv(sys.executable,[sys.executable]+sys.argv)   # l'inventario dipende dall'ordine degli insiemi: cosi' il disco viene sempre uguale
    costruisci()
