"""moderni.py : comandi moderni selezionabili (croce = direzione sullo schermo). Vive nel blocco dei sottotitoli (0x801F3000), quindi nessuna lettura in piu'.
Uso: costruisci.py ita|eng moderni. Agganci: Akira (AKRPRG), Devilman (DEVILPRG), schermata Option (OPNPRG), salvataggio e caricamento (MCDPRG, bit 3 delle opzioni)."""
import struct
GIRO=340
TESTI=dict(ita=('Movimento (sinistra/destra): classico','Movimento (sinistra/destra): moderno'),eng=('Movement (left/right): classic','Movement (left/right): modern'))
VOCE='''mostra: la t9,mvar
 lw t1,4(t9)             ; schermata Option aperta?
 nop
 beqz t1,voce
 addiu t1,t1,-1
 sw t1,4(t9)
 lw t2,8(t9)
 addiu t3,zero,1
 bnez t2,mpronto
 sw t3,8(t9)
 la a0,rfont
 li a1,0x8000bf80
 jal 0x80047b3c
 nop
 la a0,rclut
 la a1,clut
 jal 0x80047b3c
 nop
mpronto: la t9,mvar
 lw t1,0(t9)
 addiu t2,zero,YOPZ
 sw t2,16(t9)
 la t0,mtesto0
 beqz t1,disegna
 nop
 la t0,mtesto1
 b disegna
 nop
voce: li t1,0x65ffffff
 addiu t2,zero,205
 sw t1,12(t9)
 sw t2,16(t9)
 sw zero,8(t9)
 lw t0,4(s1)
'''
CODICE='''
mvar: .word 0,0,0,0x65ffffff,205   ; modo, fotogrammi del menu, carattere caricato, colore, altezza
mbase: .word 0,0,0,0               ; direzione tenuta, visuale di prima, correzione dopo un cambio d'inquadratura
mdir: .byte 255,0,64,32,128,255,96,255,192,224,255,255,160,255,255,255
; a0 tasti tenuti -> t1 angolo voluto (>=2048), oppure 255 se nessuna direzione. Si puo' chiamare piu' volte per fotogramma.
mvoluto: la t9,mbase
 srl t0,a0,12
 andi t0,t0,15
 la t1,mdir
 addu t1,t1,t0
 lbu t1,0(t1)
 lui t2,0x8007
 lw t2,0x6ae4(t2)        ; telecamera
 addiu t3,zero,255
 lhu t2,30(t2)
 beq t1,t3,mvuoto
 sll t1,t1,4
 lw t3,0(t9)
 lw t4,4(t9)
 lw t5,8(t9)
 sw t2,4(t9)
 beq t3,t0,mtenuta
 sw t0,0(t9)
 b mvai
 move t5,zero            ; direzione nuova: vale la visuale di adesso
mtenuta: subu t4,t2,t4
 addiu t6,t4,96
 andi t6,t6,4095
 sltiu t6,t6,193
 bnez t6,mvai            ; telecamera che segue: la direzione la segue
 nop
 subu t5,t5,t4           ; stacco: si continua dritto
mvai: sw t5,8(t9)
 addu t1,t1,t2
 addu t1,t1,t5
 jr ra
 addiu t1,t1,2048
mvuoto: sw zero,0(t9)
 jr ra
 addiu t1,zero,255
; a0 tenuti, a1 premuti, a2 indirizzo dell'angolo -> v0, v1: gira il personaggio e mette "avanti"
mcuore: addiu sp,sp,-24
 sw ra,16(sp)
 jal mvoluto
 nop
 lw ra,16(sp)
 addiu sp,sp,24
 addiu t3,zero,255
 beq t1,t3,mfermo
 lhu t7,0(a2)
 addiu t4,zero,GIRO
 subu t8,t1,t7
 addiu t8,t8,2048
 andi t8,t8,4095
 addiu t8,t8,-2048
 slt t5,t4,t8
 bnez t5,mgira
 nop
 subu t4,zero,t4
 slt t5,t8,t4
 bnez t5,mgira
 nop
 move t4,t8
mgira: addu t7,t7,t4
 andi t7,t7,4095
 sh t7,0(a2)
 subu t8,t8,t4
 addiu t8,t8,1024
 sltiu t8,t8,2049
 andi v0,a0,0x0fff
 beqz t8,mprem           ; prima si volta
 andi t3,a1,0xf000
 ori v0,v0,0x1000
mprem: andi v1,a1,0x0fff
 beqz t3,mfine
 nop
 ori v1,v1,0x1000
mfine: jr ra
 nop
mfermo: andi v0,a0,0x0fff
 jr ra
 andi v1,a1,0x0fff
; a0 tenuti, a1 premuti, a2 indirizzo dell'angolo -> v0, v1: croce rispetto al personaggio (avanti, destra, dietro, sinistra) senza girarlo; t8 scarto 0-4095
mrelat: addiu sp,sp,-24
 sw ra,16(sp)
 jal mvoluto
 nop
 lw ra,16(sp)
 addiu sp,sp,24
 addiu t3,zero,255
 beq t1,t3,mfermo
 lhu t7,0(a2)
 nop
 subu t8,t1,t7
 andi t8,t8,4095
 addiu t7,t8,512
 srl t7,t7,10
 andi t7,t7,3
 addiu t3,zero,0x1000
 sllv t3,t3,t7
 andi v0,a0,0x0fff
 or v0,v0,t3
 andi t4,a1,0xf000
 beqz t4,mrfine
 andi v1,a1,0x0fff
 or v1,v1,t3
mrfine: jr ra
 nop
; ---- Akira: al posto di jal 0x800b0c00. Stati: 0 normale, 2 triangolo tenuto, 7 in aria, 10 spinge una cassa; R2 tenuto = comandi classici
makira: la t0,mvar
 lw t0,0(t0)
 lui t1,0x8007
 beqz t0,maclas
 lw t2,0x6b20(t1)
 lhu t4,0x6aac(t1)
 lh t3,1334(t2)
 andi t6,t4,2
 bnez t6,maclas
 lhu t5,0x6ac0(t1)
 addiu t6,zero,10
 beq t3,t6,mavai
 addiu t6,zero,2
 beq t3,t6,mavai
 addiu t6,zero,7
 beq t3,t6,mavai
 nop
 bnez t3,maclas
 nop
mavai: addiu sp,sp,-40
 sw ra,16(sp)
 sw a0,20(sp)
 sw t4,24(sp)
 sw t5,28(sp)
 move a0,t4
 move a1,t5
 addiu t6,zero,10
 beq t3,t6,macassa
 addiu a2,t2,50
 jal mcuore
 nop
 b mausa
 nop
macassa: jal mrelat
 nop
 andi t3,v0,0xe000       ; di lato o indietro: lascia la cassa
 beqz t3,mausa
 nop
 andi v0,v0,0x0fff
 ori v0,v0,0x4000
mausa: lui t1,0x8007
 sh v0,0x6aac(t1)
 sh v1,0x6ac0(t1)
 jal 0x800b0c00
 lw a0,20(sp)
 lui t1,0x8007
 lw t4,24(sp)
 lw t5,28(sp)
 sh t4,0x6aac(t1)
 sh t5,0x6ac0(t1)
 lw ra,16(sp)
 nop
 jr ra
 addiu sp,sp,40
maclas: j 0x800b0c00
 nop
; ---- Devilman: s0 combattente, s4 tenuti, s6 premuti; torna a 800bcba0 o 800bccd4
mdevil: la t0,mvar
 lw t0,0(t0)
 lui t1,0x8010
 beqz t0,mdclas
 lw t1,-6688(t1)
 nop
 bne t1,s0,mdclas        ; solo il giocatore
 move a3,ra
 move a0,s4
 move a1,s6
 jal mcuore
 addiu a2,s0,62
 la t9,mbase             ; il doppio tocco vale solo ripetendo la stessa direzione
 andi t0,a1,0xf000
 beqz t0,mdtocco
 lw t1,12(t9)
 nop
 beq t0,t1,mdtocco
 sw t0,12(t9)
 sh zero,840(s0)
mdtocco: nop
 li t0,0xffff0000
 and s4,s4,t0
 or s4,s4,v0
 and s6,s6,t0
 or s6,s6,v1
 move ra,a3
mdclas: andi v0,s4,0x8000
 bnez v0,mdfine
 nop
 li ra,0x800bccd4
mdfine: jr ra
 nop
; colpi: a0 combattente, a2 tenuti, a3 premuti -> croce rispetto al personaggio, poi 0x800bff54
mcolpi: la t0,mvar
 lw t0,0(t0)
 lui t1,0x8010
 beqz t0,mcvai
 lw t1,-6688(t1)
 nop
 bne t1,a0,mcvai
 or t0,a2,a3
 andi t0,t0,0x30         ; con O e T la croce resta quella del manuale (giu' + O, T + O + giu')
 bnez t0,mcvai
 nop
 addiu sp,sp,-40
 sw ra,16(sp)
 sw a0,20(sp)
 sw a1,24(sp)
 sw a2,28(sp)
 sw a3,32(sp)
 move t6,a0
 move a0,a2
 move a1,a3
 jal mrelat
 addiu a2,t6,62
 lw ra,16(sp)
 lw a0,20(sp)
 lw a1,24(sp)
 lw a2,28(sp)
 lw a3,32(sp)
 li t0,0xffff0000        ; nei bit alti il gioco passa le sue richieste (0x40000 = trasformazione)
 and a2,a2,t0
 or a2,a2,v0
 and a3,a3,t0
 or a3,a3,v1
 addiu sp,sp,40
mcvai: j 0x800bff54
 nop
; L2 o R2 tenuti: sinistra/destra girano verso la direzione premuta. Torna a 800bc6c4 (sinistra) o 800bc6e8
mpresa: la t0,mvar
 lw t0,0(t0)
 lui t1,0x8010
 beqz t0,mpclas
 lw t1,-6688(t1)
 nop
 bne t1,s0,mpclas
 move a3,ra
 move a0,s4
 move a1,s6
 jal mrelat
 addiu a2,s0,62
 move ra,a3
 li t0,0xffff0fff
 addiu t3,zero,255
 beq t1,t3,mpclas        ; nessuna direzione
 and s4,s4,t0
 addiu t4,t8,-64
 sltiu t4,t4,3969
 beqz t4,mpclas          ; gia' voltato
 sltiu t4,t8,2048
 bnez t4,mpclas
 ori s4,s4,0x2000
 xori s4,s4,0xa000
mpclas: andi v0,s4,0x8000
 bnez v0,mpfine
 nop
 li ra,0x800bc6e8
mpfine: jr ra
 nop
; ---- schermata Option
mmenu: addiu sp,sp,-24
 sw ra,16(sp)
 la t9,mvar
 lui t0,0x8007
 lw t1,0x6b18(t0)
 lhu t2,0x6ac0(t0)
 addiu t3,zero,3
 lw t4,1560(t1)
 sw t3,4(t9)
 li t5,0x64383838
 bne t4,t3,mspento
 andi t2,t2,0xa000
 li t5,0x64808080
 beqz t2,mspento
 lw t6,0(t9)
 nop
 xori t6,t6,1
 sw t6,0(t9)
 sw t5,12(t9)
 move a0,zero
 addiu a1,zero,120
 jal 0x800171cc
 addiu a2,zero,120
 b mmfine
 nop
mspento: sw t5,12(t9)
mmfine: lui v0,0x8007
 lhu v0,0x6ac0(v0)
 lw ra,16(sp)
 nop
 jr ra
 addiu sp,sp,24
; ---- salvataggio (bit 3 delle opzioni) e caricamento
msalva: la t9,mvar
 lw t0,0(t9)
 lw t1,92(s0)
 sll t0,t0,3
 or t1,t1,t0
 j 0x8005ec94
 sw t1,92(s0)
mcarica: lw t5,92(t2)
 la t9,mvar
 srl t5,t5,3
 andi t5,t5,1
 sw t5,0(t9)
 lui a0,0x8007
 lw v1,27384(a0)
 j 0x801d1c84
 nop
'''
Y=175
def trasforma(c):
    def r(a,b):
        nonlocal c; assert c.count(a)==1,(a,c.count(a)); c=c.replace(a,b)
    r('mostra: lw t0,4(s1)\n',VOCE.replace('YOPZ',str(Y)))
    r(' lui a0,0x65ff\n ori a0,a0,0xffff\n sw a0,4(a2)\n',' la a0,mvar\n lw a0,12(a0)\n nop\n sw a0,4(a2)\n')
    r(' addiu t4,zero,205\n move t3,t0\n',' la t4,mvar\n lw t4,16(t4)\n move t3,t0\n')
    return c+CODICE.replace('GIRO',str(GIRO))
def testi(ling,codifica):
    return ''.join(f'mtesto{i}: .byte '+','.join(map(str,codifica(t)))+',0\n' for i,t in enumerate(TESTI[ling]))
J=lambda op,a:op<<26|(a>>2&0x3ffffff)
def ganci(lab):
    """(file, posizione, parola di prima, parola nuova, indirizzo in memoria)"""
    return [('PROG/AKRPRG.BIN',0x9ec,J(3,0x800b0c00),J(3,lab['makira']),0x800b09ec),
     ('PROG/DEVILPRG.BIN',0x11d10,0x32828000,J(3,lab['mdevil']),0x800bcb98),('PROG/DEVILPRG.BIN',0x11d14,0x1040004d,0,0x800bcb9c),
     ('PROG/DEVILPRG.BIN',0x16e38,J(3,0x800bff54),J(3,lab['mcolpi']),0x800c1cc0),
     ('PROG/DEVILPRG.BIN',0x11834,0x32828000,J(3,lab['mpresa']),0x800bc6bc),('PROG/DEVILPRG.BIN',0x11838,0x10400009,0,0x800bc6c0),
     ('PROG/OPNPRG.BIN',0x3834,0x3c028007,J(3,lab['mmenu']),0x800b3834),('PROG/OPNPRG.BIN',0x3838,0x94426ac0,0,0x800b3838),
     ('PROG/MCDPRG.BIN',0x194c,J(3,0x8005ec94),J(3,lab['msalva']),0x801d194c),
     ('PROG/MCDPRG.BIN',0x1c7c,0x3c048007,J(2,lab['mcarica']),0x801d1c7c),('PROG/MCDPRG.BIN',0x1c80,0x8c836af8,0,0x801d1c80)]
def applica(m,leggi,lab):
    for f,p,a,b,_ in ganci(lab):
        d=bytearray(m.get(f) or leggi(f)); v=struct.unpack_from('<I',d,p)[0]; assert v==a,(f,hex(p),hex(v),hex(a)); struct.pack_into('<I',d,p,b); m[f]=bytes(d)
