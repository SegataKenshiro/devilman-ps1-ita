"""Sottotitoli delle voci. costruisci({serie:{voce:[(inizio s, fine s, testo)]}}) -> (blocco basso: font, blocco alto: codice+testi); exe(dati) -> programma con gli agganci.
Memoria: font 4bpp 256x64 a 0x8000BF80 (8 KB); codice, tabelle e testi da 0x801F3000 a 0x801FE000; pacchetti grafici 0x801FE000-0x801FE800; pacchetti delle pronunce nei titoli di coda 0x801FC800-0x801FE000.
Disco: settori vuoti a fine traccia 1, da 78380. VRAM: 960,256 (64x64) e tavolozza a 960,320."""
import sys,os,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from mipsasm import Asm
QUI=os.path.dirname(os.path.abspath(__file__))
BASSO,ALTO,PAC,PACT=0x8000BF80,0x801F3000,0x801FE000,0x801FC800; LBA=78380; CAR=0x80012cd8
LETTERE="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,!?':;-\"()%/&…ÀÈÉÌÒÙàèéìòù"
DY=111; CORPO=14; ALT=18; PASSO=15; MAXL=300; UN=10   # UN = fotogrammi per unita' di tempo
def _font():
    f=ImageFont.truetype(QUI+'/font/Cabin-SemiBold.ttf',CORPO); im=np.zeros((64,256),np.uint8); x=y=0; tab=[]; base=15
    for c in LETTERE:
        g=Image.new('L',(40,ALT)); ImageDraw.Draw(g).text((4,base-1),c,font=f,fill=255,anchor='ls'); a=np.array(g).astype(int)
        p=np.pad(a,1); o=np.max([p[1+i:p.shape[0]-1+i,1+j:p.shape[1]-1+j] for i in(-1,0,1) for j in(-1,0,1)],0)
        m=o>90; s=np.where(m,1+np.round(a/255*14),0).astype(np.uint8); col=np.where(m.any(0))[0]; l,r=col[0],col[-1]+1; w=r-l
        if x+w>256: x=0;y+=ALT
        assert y+ALT<=64,c
        im[y:y+ALT,x:x+w]=s[:,l:r]; adv=f.getlength(c); tab.append((x,y,w,int(round(adv)),l-4)); x+=w
    return im,tab
FONT,TAB=_font()
COD={c:i+3 for i,c in enumerate(LETTERE)}; COD[' ']=2; COD['\n']=1
def larga(t): return sum(4 if c==' ' else TAB[COD[c]-3][3] for c in t)
def impagina(t):
    """manda a capo in 1-2 righe equilibrate; None se non sta in due righe"""
    t=t.replace('’',"'").replace('“','"').replace('”','"').replace('...','…')
    if '\n' in t: return t if all(larga(r)<=MAXL for r in t.split('\n')) and t.count('\n')<2 else None
    if larga(t)<=MAXL*0.72: return t
    p=t.split(' '); v=[(max(larga(' '.join(p[:i])),larga(' '.join(p[i:])))-(12 if p[i-1][-1] in '.,!?…;:' else 0),i) for i in range(1,len(p))]
    if not v: return None
    m,i=min(v); a,b=' '.join(p[:i]),' '.join(p[i:])
    return a+'\n'+b if max(larga(a),larga(b))<=MAXL else None
def _codifica(t): return bytes(COD[c] for c in t)
CODICE='''
hook: addiu sp,sp,-48
 sw ra,40(sp)
 sw a0,16(sp)
 sw a1,20(sp)
 sw s1,24(sp)
 sw s2,28(sp)
 addiu a0,zero,-1
 jal 0x800419d4
 nop
 move s2,v0              ; s2 = adesso
 la s1,var
 lui t0,0x8007
 lhu t1,0x6b78(t0)       ; stato del gestore voci
 lw t2,0x6ae8(t0)
 lw t3,0x6af8(t0)
 andi t1,t1,0x3f
 lhu t4,218(t2)
 nop
 andi t4,t4,0x80
 beqz t4,muta
 nop
 sw s2,12(s1)            ; ultima volta con voce in corso
muta: sltiu t5,t1,10
 beqz t5,nonpronto
 addiu t6,zero,1
 sw t6,0(s1)             ; armato
nonpronto: addiu t6,zero,10
 bne t1,t6,mostra
 lw t5,0(s1)
 nop
 beqz t5,mostra
 sw zero,0(s1)
 sw s2,8(s1)             ; inizio
 sw s2,12(s1)
 sw zero,4(s1)
 lw t5,8(t3)             ; serie 1-5
 lw t6,0(t2)             ; numero voce
 addiu t5,t5,-1
 sltiu t7,t5,5
 beqz t7,mostra
 sll t5,t5,3
 la t7,serie
 addu t7,t7,t5
 lw t8,4(t7)             ; quante
 lw t7,0(t7)
 sltu t8,t6,t8
 beqz t8,mostra
 sll t6,t6,1
 addu t7,t7,t6
 lhu t7,0(t7)
 nop
 beqz t7,mostra
 lui t8,0x801f
 addu t7,t7,t8
 sw t7,4(s1)
 la a0,rfont
 li a1,0x8000bf80
 jal 0x80047b3c
 nop
 la a0,rclut
 la a1,clut
 jal 0x80047b3c
 nop
mostra: lw t0,4(s1)
 nop
 beqz t0,fine
 lw t1,8(s1)
 lw t2,12(s1)
 subu t1,s2,t1           ; trascorsi
 subu t2,s2,t2           ; da quando tace
 sltiu t3,t1,72
 bnez t3,vivo
 sltiu t3,t2,48
 bnez t3,vivo
 nop
 sw zero,4(s1)
 b fine
 nop
vivo: addiu t2,zero,6554  ; diviso 10
 mult t1,t2
 mflo t1
 srl t1,t1,16
pag: lbu t2,0(t0)
 addiu t4,zero,255
 bne t2,t4,pag2
 lbu t3,1(t0)
 sw zero,4(s1)
 b fine
 nop
pag2: sltu t4,t1,t2
 bnez t4,fine
 sltu t4,t1,t3
 bnez t4,disegna
 addiu t0,t0,2
salta: lbu t2,0(t0)
 addiu t0,t0,1
 bnez t2,salta
 nop
 b pag
 nop
; ---- disegno: t0 = testo
disegna: li t9,PAC
 li t1,0x02000000
 la a3,glifi
 addiu a2,t9,12          ; prossimo pacchetto
 li t2,0x00ffffff
 and t3,a2,t2
 or t1,t1,t3
 sw t1,0(t9)
 li t1,0xe100041f
 sw t1,4(t9)
 lui t1,0xe200
 sw t1,8(t9)
 move v1,t9              ; ultimo pacchetto scritto
 ; quante righe?
 addiu t4,zero,205
 move t3,t0
conta: lbu t5,0(t3)
 addiu t3,t3,1
 beqz t5,riga
 addiu t6,zero,1
 bne t5,t6,conta
 nop
 addiu t4,t4,-PASSO
 b conta
 nop
riga: move t3,t0         ; larghezza della riga
 move t7,zero
largh: lbu t5,0(t3)
 addiu t3,t3,1
 sltiu t6,t5,2
 bnez t6,fattol
 sll t5,t5,2
 addu t5,t5,a3
 lb t5,3(t5)
 b largh
 addu t7,t7,t5
fattol: srl t7,t7,1
 addiu t6,zero,160
 subu t7,t6,t7           ; x
let: lbu t5,0(t0)
 addiu t0,t0,1
 beqz t5,catena
 addiu t6,zero,1
 bne t5,t6,glifo
 nop
 b riga
 addiu t4,t4,PASSO
glifo: sll t5,t5,2
 addu t5,t5,a3
 lbu t6,2(t5)            ; larghezza, 0 = spazio; bit 6-7 = rientro
 lb v0,3(t5)
 beqz t6,avanza
 srl t8,t6,6
 andi t6,t6,0x3f
 subu t8,t7,t8
 andi t8,t8,0xffff
 sll a0,t4,16
 or t8,t8,a0
 sw t8,8(a2)
 lui a0,0x65ff
 ori a0,a0,0xffff
 sw a0,4(a2)
 lhu t8,0(t5)            ; u,v
 lui a0,0x503c
 or t8,t8,a0
 sw t8,12(a2)
 lui a0,ALT
 or t6,t6,a0
 sw t6,16(a2)
 addiu t8,a2,20
 li a0,0x00ffffff
 and t8,t8,a0
 lui a0,0x0400
 or t8,t8,a0
 sw t8,0(a2)
 move v1,a2
 addiu a2,a2,20
avanza: b let
 addu t7,t7,v0
; ---- aggancio in coda alla lista: davanti a tutto
catena: jal aggancia
 nop
 b fine
 nop
aggancia: lw t0,4(s0)
 li t1,0x00ffffff
 li t5,0x00071280
cerca: lw t2,0(t0)
 nop
 and t3,t2,t1
 beq t3,t1,lega
 nop
 beq t3,t5,lega
 lui t4,0x8000
 b cerca
 or t0,t3,t4
lega: lui t4,0xff00
 and t2,t2,t4
 and t6,t9,t1
 or t2,t2,t6
 sw t2,0(t0)
 lw t2,0(v1)
 nop
 and t2,t2,t4
 or t2,t2,t3
 jr ra
 sw t2,0(v1)
; ---- titoli di coda: pronuncia a destra dei nomi in kanji (oggetti di ENDPRG: 40 da 136 byte)
fine: lui t0,0x800e
 lw t1,0(t0)
 li t2,0x800e0444
 bne t1,t2,esci
 nop
 lw t1,0x47b8(t0)
 li t2,0x800e3b14
 bne t1,t2,esci
 nop
 li s1,0x800e87cc
 addiu s2,zero,40
 li t9,PACT
 move a2,t9
slot: lw t0,80(s1)
 la t1,nomi
 sltiu t2,t0,137
 beqz t2,prossimo
 sll t0,t0,1
 addu t0,t0,t1
 lhu t0,0(t0)
 lui t1,0x801f
 beqz t0,prossimo
 addu t0,t0,t1
 lw t7,12(s1)
 lbu t5,0(t0)             ; mezza larghezza dei kanji + 6
 lbu t6,1(t0)             ; larghezza della pronuncia
 lw t4,16(s1)
 addiu t7,t7,160
 addu t8,t7,t5
 addu t3,t8,t6
 slti t3,t3,313
 bnez t3,adestra
 nop
 subu t8,t7,t5            ; non ci sta a destra: va a sinistra
 subu t8,t8,t6
adestra: lw t1,84(s1)    ; titoli della versione TV (operazione 2, dissolvenza 20): sotto i kanji
 addiu t2,zero,2
 lw t3,120(s1)
 bne t1,t2,altri
 addiu t2,zero,20
 bne t3,t2,altri
 nop
 subu t8,t7,t5
 lw t4,16(s1)
 addiu t8,t8,6
 addiu t4,t4,13
altri: move t7,t8
 addiu t4,t4,DY
 addiu t5,t4,20
 sltiu t5,t5,262
 beqz t5,prossimo
 addiu t0,t0,2
 li t5,PACT+5700
 sltu t5,a2,t5
 beqz t5,prossimo
 lbu a0,54(s1)
 lbu t5,53(s1)
 lbu t6,52(s1)
 sll a0,a0,8
 or a0,a0,t5
 sll a0,a0,8
 or a0,a0,t6
 lui t5,0x6600             ; con trasparenza additiva come i kanji
 or a0,a0,t5              ; colore = luminosita' del nome
 la a3,glifi
 move a1,a2               ; testa: pagina del carattere (col retino acceso, come il gioco)
 addiu t5,a2,8
 li t3,0x00ffffff
 and t5,t5,t3
 lui t3,0x0100
 or t5,t5,t3
 sw t5,0(a2)
 li t5,0xe100063f
 sw t5,4(a2)
 move v1,a2
 addiu a2,a2,8
lett: lbu t5,0(t0)
 addiu t0,t0,1
 beqz t5,lega2
 sll t5,t5,2
 addu t5,t5,a3
 lbu t6,2(t5)
 lb v0,3(t5)
 beqz t6,lavanza
 srl t8,t6,6
 andi t6,t6,0x3f
 subu t8,t7,t8
 andi t8,t8,0xffff
 sll t3,t4,16
 or t8,t8,t3
 sw t8,8(a2)
 sw a0,4(a2)
 lhu t8,0(t5)
 lui t3,0x503c
 or t8,t8,t3
 sw t8,12(a2)
 lui t3,ALT
 or t6,t6,t3
 sw t6,16(a2)
 addiu t8,a2,20           ; una lettera per pacchetto: la coda della GPU tiene 16 parole
 li t3,0x00ffffff
 and t8,t8,t3
 lui t3,0x0400
 or t8,t8,t3
 sw t8,0(a2)
 move v1,a2
 addiu a2,a2,20
lavanza: b lett
 addu t7,t7,v0
lega2: lhu t1,76(s1)     ; inserita subito dopo i kanji: stesse dissolvenze
 lh t2,74(s1)
 xori t1,t1,1
 sll t1,t1,2
 sll t2,t2,3
 addu t1,t1,t2
 addu t1,t1,s1
 lw t1,56(t1)             ; ultimo poligono usato dall'oggetto
 li t4,0x00ffffff
 beqz t1,prossimo
 nop
 lw t2,0(t1)
 li t5,PACT&0xffffff
 and t3,t2,t4
 subu t5,t3,t5
 sltiu t5,t5,0x1800
 bnez t5,prossimo         ; gia' legata
 lui t5,0xff00
 and t2,t2,t5
 and t6,a1,t4
 or t2,t2,t6
 sw t2,0(t1)
 lw t2,0(v1)
 nop
 and t2,t2,t5
 or t2,t2,t3
 sw t2,0(v1)
prossimo: addiu s2,s2,-1
 bnez s2,slot
 addiu s1,s1,136
 la s1,var
 bne a2,t9,cisono
 nop
 b esci
 sw zero,16(s1)
cisono: lw t1,16(s1)
 addiu t2,zero,1
 bnez t1,esci             ; carattere gia' caricato per questi titoli
 sw t2,16(s1)
 la a0,rfont
 li a1,0x8000bf80
 jal 0x80047b3c
 nop
 la a0,rclut
 la a1,clut
 jal 0x80047b3c
 nop
esci: lw a0,16(sp)
 lw a1,20(sp)
 lw s1,24(sp)
 lw s2,28(sp)
 lw ra,40(sp)
 addiu sp,sp,48
 j 0x80047fb4
 nop
var: .word 1,0,0,0,0
rfont: .half 960,256,64,64
rclut: .half 960,320,16,1
'''
CARICA='''
 addiu sp,sp,-48
 sw ra,40(sp)
 sw a0,36(sp)
 sw s0,32(sp)
 la s0,tab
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
 lw a0,36(sp)
 lw s0,32(sp)
 j 0x80017458
 addiu sp,sp,48
tab: .word %d,%d,4
 .word %d,%d,%d
 .word 0
'''
ETICHETTE={}
def costruisci(serie,moderni=None):
    """moderni: None oppure la lingua, per aggiungere i comandi moderni"""
    import moderni as M
    b=(FONT[:,0::2]|FONT[:,1::2]<<4).astype(np.uint8).tobytes(); assert len(b)==8192
    a=Asm(ALTO); a.add((M.trasforma(CODICE) if moderni else CODICE).replace('PASSO',str(PASSO)).replace('PACT+5700',hex(PACT+5700)).replace('PACT',hex(PACT)).replace('DY',str(DY)).replace('PAC',hex(PAC)).replace('ALT',str(ALT)))
    if moderni: a.add(M.testi(moderni,_codifica)); a.add('.align 2')
    clut=[0]+[0x8000|(lambda v:v|v<<5|v<<10)(round(k/14*30)) for k in range(15)]
    a.add('clut: .half '+','.join(map(str,clut))); a.add('.align 2')
    gl=[(0,0,0,0)]*2+[(0,0,0,4)]+[(x,y,w|(max(0,-l)&3)<<6,adv) for x,y,w,adv,l in TAB]
    a.add('glifi: .byte '+','.join(str(v) for g in gl for v in g)); a.add('.align 2')
    a.add('serie: .word '+','.join(f's{k},{max(serie.get(k,{0:0}))+1 if serie.get(k) else 0}' for k in range(1,6)))
    nt={int(n):bytes([int(m)+6,larga(t)])+_codifica(t)+b'\0' for n,m,t in (z.rstrip('\n').split('|') for z in open(QUI+'/../testo/nomi-titoli.txt',encoding='utf8') if z[0]!='#')}
    tn=Asm(ALTO); tn.lines=list(a.lines); tn.add('nomi: '+'\n'+'\n'.join(f's{k}:' for k in range(1,6))); pn=ALTO+len(tn.build())+274-0x801F0000; on=[0]*137; bn=b''
    for n,z in nt.items(): on[n]=pn+len(bn); bn+=z
    a.add('nomi: .half '+','.join(map(str,on))); a.add('.byte '+','.join(map(str,bn))); a.add('.align 2')
    # i testi seguono il codice; le tabelle vanno dopo
    vuoto=Asm(ALTO); vuoto.lines=list(a.lines); vuoto.add('\n'.join(f's{k}:' for k in range(1,6))); base=ALTO+len(vuoto.build())
    dati=bytearray(); pos={}; tav={}; visti={}
    q=base
    for k in range(1,6):
        if not serie.get(k): tav[k]=(q,[]); continue
        n=max(serie[k])+1; tav[k]=(q,[0]*n); q+=n*2
    for k in range(1,6):
        for v,pg in sorted(serie.get(k,{}).items()):
            r=bytearray()
            for i,f,t in pg:
                i,f=round(i*60/UN),max(round(i*60/UN)+1,round(f*60/UN)); assert f<255,(k,v,f)
                r+=bytes([i,f])+_codifica(t)+b'\0'
            r=bytes(r+b'\xff')
            if r not in visti: visti[r]=q+len(dati); dati+=r
            tav[k][1][v]=visti[r]-0x801F0000
    a.add('\n'.join(f's{k}: '+(('.half '+','.join(map(str,tav[k][1]))) if tav[k][1] else '') for k in range(1,6)))
    c=a.build(); ETICHETTE.update(a.labels); assert ALTO+len(c)==q,(hex(ALTO+len(c)),hex(q)); alto=c+dati; assert ALTO+len(alto)<=PACT,('troppo lungo',len(alto),PACT-ALTO)
    return b,alto
def settori(basso,alto): return basso.ljust(8192,b'\0')+alto.ljust((len(alto)+2047)//2048*2048,b'\0')
def exe(d,nalto):
    d=bytearray(d); o=lambda x:x-0x80010000+0x800
    c=Asm(CAR); c.add(CARICA%(LBA,BASSO,LBA+4,ALTO,nalto)); c=c.build(); assert len(c)<=460; d[o(CAR):o(CAR)+len(c)]=c
    for i,v,n in((0x80016770,0x80017458,CAR),(0x80011f0c,0x80047fb4,ALTO)):
        assert struct.unpack_from('<I',d,o(i))[0]==0x0c000000|(v>>2&0x3ffffff),hex(i); struct.pack_into('<I',d,o(i),0x0c000000|(n>>2&0x3ffffff))
    return bytes(d)
