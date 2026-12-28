#!/usr/bin/env python3
"""Assemblatore MIPS R3000 minimo (PlayStation), con etichette e pool di costanti.

Uso:  a=Asm(0x801EA000); a.add('''testo'''); b=a.build()  -> bytes (little endian)
Sintassi: un'istruzione per riga, commenti con ';' o '#', etichette 'nome:'.
Niente riempimento automatico dei ritardi di salto: i 'nop' si scrivono a mano.
Pseudo: li r,imm32 (sempre 2 istruzioni), la r,etichetta (2 istruzioni), move, nop, b, beqz, bnez, neg.
Direttive: .word v[,v...]  .half v[,..]  .byte v[,..]  .align n  .ascii "..."  .space n
"""
import re,struct

REG={f'${n}':i for i,n in enumerate('zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra'.split())}
REG.update({n[1:]:i for n,i in list(REG.items())}); REG.update({f'${i}':i for i in range(32)}); REG['s8']=REG['$s8']=30
R3={'add':0x20,'addu':0x21,'sub':0x22,'subu':0x23,'and':0x24,'or':0x25,'xor':0x26,'nor':0x27,'slt':0x2a,'sltu':0x2b,
    'sllv':4,'srlv':6,'srav':7}
SH={'sll':0,'srl':2,'sra':3}
IMM={'addi':8,'addiu':9,'slti':10,'sltiu':11,'andi':12,'ori':13,'xori':14}
MEM={'lb':0x20,'lh':0x21,'lw':0x23,'lbu':0x24,'lhu':0x25,'sb':0x28,'sh':0x29,'sw':0x2b}
BR2={'beq':4,'bne':5}
BR1={'blez':6,'bgtz':7}
REGIMM={'bltz':0,'bgez':1}

class Asm:
    def __init__(s,org): s.org=org; s.lines=[]
    def add(s,txt): s.lines+=txt.splitlines()
    def _val(s,x,lab):
        x=x.strip()
        if x in lab: return lab[x]
        m=re.fullmatch(r'%hi\((.+)\)',x)
        if m: v=s._val(m.group(1),lab); return ((v+0x8000)>>16)&0xffff
        m=re.fullmatch(r'%lo\((.+)\)',x)
        if m: return s._val(m.group(1),lab)&0xffff
        return int(eval(x,{},dict(lab)))
    def _size(s,op,args):
        if op in ('li','la'): return 8
        if op=='.word': return 4*len(args)
        if op=='.half': return 2*len(args)
        if op=='.byte': return len(args)
        if op=='.space': return int(eval(args[0]))
        return 4
    def _parse(s):
        out=[]
        for ln in s.lines:
            ln=re.split(r'[;#]',ln,maxsplit=1)[0].strip() if not ln.strip().startswith('.ascii') else ln.strip()
            while True:
                m=re.match(r'^([A-Za-z_][\w.]*):\s*(.*)$',ln)
                if not m: break
                out.append(('label',m.group(1))); ln=m.group(2).strip()
            if not ln: continue
            if ln.startswith('.ascii'):
                t=re.search(r'"(.*)"',ln).group(1).encode('latin1').decode('unicode_escape').encode('latin1')
                out.append(('.raw',t)); continue
            p=ln.split(None,1); op=p[0].lower(); args=[a.strip() for a in p[1].split(',')] if len(p)>1 else []
            out.append((op,args))
        return out
    def build(s):
        items=s._parse(); lab={}; pc=s.org
        SALTI={'j','jal','jr','jalr','b','beq','bne','beqz','bnez','blez','bgtz','bltz','bgez'}
        prec=None
        for op,args in items:
            if op=='label': continue
            if prec in SALTI and op in ('li','la'): raise ValueError(f'{op} {args} nel ritardo di un salto: sono 2 istruzioni')
            prec=op
        for op,args in items:
            if op=='label': lab[args]=pc; continue
            if op=='.align':
                n=1<<int(args[0]); pc=(pc+n-1)&~(n-1); continue
            if op=='.raw': pc+=len(args); continue
            pc+=s._size(op,args)
        s.labels=lab; out=bytearray(); pc=s.org
        def r(x): return REG[x.strip().lower()]
        def emit(w):
            nonlocal pc; out.extend(struct.pack('<I',w&0xffffffff)); pc+=4
        for op,args in items:
            if op=='label': continue
            if op=='.align':
                n=1<<int(args[0])
                while pc%n: out.append(0); pc+=1
                continue
            if op=='.raw': out.extend(args); pc+=len(args); continue
            if op=='.word':
                for a in args: emit(s._val(a,lab))
                continue
            if op=='.half':
                for a in args: out.extend(struct.pack('<H',s._val(a,lab)&0xffff)); pc+=2
                continue
            if op=='.byte':
                for a in args: out.append(s._val(a,lab)&0xff); pc+=1
                continue
            if op=='.space':
                n=int(eval(args[0])); out.extend(b'\0'*n); pc+=n; continue
            def off(t):
                d=(s._val(t,lab)-(pc+4))>>2
                assert -0x8000<=d<0x8000,(op,args); return d&0xffff
            if op=='nop': emit(0)
            elif op=='move': emit((r(args[1])<<21)|(r(args[0])<<11)|0x21)
            elif op=='neg': emit((r(args[1])<<16)|(r(args[0])<<11)|0x23)
            elif op in ('li','la'):
                v=s._val(args[1],lab)&0xffffffff; d=r(args[0])
                emit((0xf<<26)|(d<<16)|(v>>16)); emit((0xd<<26)|(d<<21)|(d<<16)|(v&0xffff))
            elif op=='lui': emit((0xf<<26)|(r(args[0])<<16)|(s._val(args[1],lab)&0xffff))
            elif op in R3:
                d,a,b=map(r,args)
                if op in ('sllv','srlv','srav'): emit((b<<21)|(a<<16)|(d<<11)|R3[op])   # sllv rd,rt,rs
                else: emit((a<<21)|(b<<16)|(d<<11)|R3[op])
            elif op in SH: emit((r(args[1])<<16)|(r(args[0])<<11)|((s._val(args[2],lab)&31)<<6)|SH[op])
            elif op in IMM: emit((IMM[op]<<26)|(r(args[1])<<21)|(r(args[0])<<16)|(s._val(args[2],lab)&0xffff))
            elif op in MEM:
                m=re.fullmatch(r'(.*)\((.+)\)',args[1]); o=s._val(m.group(1) or '0',lab)&0xffff
                emit((MEM[op]<<26)|(r(m.group(2))<<21)|(r(args[0])<<16)|o)
            elif op in BR2: emit((BR2[op]<<26)|(r(args[0])<<21)|(r(args[1])<<16)|off(args[2]))
            elif op=='beqz': emit((4<<26)|(r(args[0])<<21)|off(args[1]))
            elif op=='bnez': emit((5<<26)|(r(args[0])<<21)|off(args[1]))
            elif op=='b': emit((4<<26)|off(args[0]))
            elif op in BR1: emit((BR1[op]<<26)|(r(args[0])<<21)|off(args[1]))
            elif op in REGIMM: emit((1<<26)|(r(args[0])<<21)|(REGIMM[op]<<16)|off(args[1]))
            elif op in ('j','jal'): emit(((2 if op=='j' else 3)<<26)|((s._val(args[0],lab)>>2)&0x3ffffff))
            elif op=='jr': emit((r(args[0])<<21)|8)
            elif op=='jalr': emit((r(args[0])<<21)|(31<<11)|9)
            elif op in ('mult','multu','div','divu'):
                emit((r(args[0])<<21)|(r(args[1])<<16)|{'mult':0x18,'multu':0x19,'div':0x1a,'divu':0x1b}[op])
            elif op=='mflo': emit((r(args[0])<<11)|0x12)
            elif op=='mfhi': emit((r(args[0])<<11)|0x10)
            else: raise ValueError(f'istruzione sconosciuta: {op} {args}')
        return bytes(out)

if __name__=='__main__':
    # autoverifica: confronta con capstone
    import capstone
    a=Asm(0x80010000); a.add('''
    inizio: addiu $sp,$sp,-24
     sw $ra,16($sp)
     lui $v0,0x8006
     lhu $v1,0x6fac($v0)
     sll $t0,$a0,4
     sllv $t1,$t2,$t3
     beq $a0,$a1,inizio
     nop
     jal 0x80022df4
     li $t0,0x801f8000
     jr $ra
     sltu $t4,$t1,$t3
    ''')
    b=a.build(); md=capstone.Cs(capstone.CS_ARCH_MIPS,capstone.CS_MODE_MIPS32+capstone.CS_MODE_LITTLE_ENDIAN)
    for i in md.disasm(b,0x80010000): print(f'{i.address:08x} {i.mnemonic} {i.op_str}')
