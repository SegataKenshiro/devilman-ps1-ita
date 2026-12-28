"""dis.py <ram o blob> <base hex> <da hex> <a hex>: disassembla MIPS I"""
import sys,struct
R='zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra'.split()
S={0:'sll',2:'srl',3:'sra',4:'sllv',6:'srlv',7:'srav',8:'jr',9:'jalr',12:'syscall',13:'break',16:'mfhi',17:'mthi',18:'mflo',19:'mtlo',24:'mult',25:'multu',26:'div',27:'divu',32:'add',33:'addu',34:'sub',35:'subu',36:'and',37:'or',38:'xor',39:'nor',42:'slt',43:'sltu'}
I={8:'addi',9:'addiu',10:'slti',11:'sltiu',12:'andi',13:'ori',14:'xori'}
M={32:'lb',33:'lh',34:'lwl',35:'lw',36:'lbu',37:'lhu',38:'lwr',40:'sb',41:'sh',42:'swl',43:'sw',46:'swr',50:'lwc2',58:'swc2'}
def dis(w,pc):
    o=w>>26;s=R[w>>21&31];t=R[w>>16&31];d=R[w>>11&31];i=w&0xffff;si=i-65536 if i>32767 else i;b='%08x'%(pc+4+si*4)
    if w==0:return 'nop'
    if o==0:
        f=w&63;n=S.get(f,'?%d'%f)
        if f<4:return f'{n} {d},{t},{w>>6&31}'
        if f<8:return f'{n} {d},{t},{s}'
        if f==8:return f'jr {s}'
        if f==9:return f'jalr {s}'
        if f in(16,18):return f'{n} {d}'
        if f in(24,25,26,27):return f'{n} {s},{t}'
        return f'{n} {d},{s},{t}'
    if o==1:return f'{["bltz","bgez"][w>>16&1]}{"al" if w>>20&1 else ""} {s},{b}'
    if o in(2,3):return f'{"j" if o==2 else "jal"} {(pc&0xf0000000)|(w&0x3ffffff)<<2:08x}'
    if o in(4,5):return f'{["beq","bne"][o-4]} {s},{t},{b}'
    if o in(6,7):return f'{["blez","bgtz"][o-6]} {s},{b}'
    if o==15:return f'lui {t},{i:#x}'
    if o in I:return f'{I[o]} {t},{s},{si if o<12 else hex(i)}'
    if o in M:return f'{M[o]} {t},{si}({s})'
    return f'.word {w:08x}'
if __name__=='__main__':
    d=open(sys.argv[1],'rb').read();B,a,z=[int(x,16) for x in sys.argv[2:5]]
    for p in range(a,z,4):
        w,=struct.unpack_from('<I',d,p-B);print('%08x  %s'%(p,dis(w,p)))
