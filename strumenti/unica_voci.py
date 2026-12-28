"""unica_voci.py <stato.mca> <voce>... : forza una voce della versione TV e controlla che nella memoria sonora arrivino i dati originali."""
import sys,os,subprocess,struct,stato,disco,sottotitoli as T
L=T.QUI+'/../lavoro/'; o=disco.apri(L+'originale/Devil Man (Japan) (Track 1).bin'); x=open(L+'file/SLPS_022.75','rb').read()[0x800:]
def dati(n):
    s=58055
    for i in range(n+1):
        h,c=struct.unpack_from('<2I',x,0x800698c8-0x80010000+8*i)
        if i==n: return s,b''.join(disco.sett(o,s+h+j) for j in range(c))
        s+=h+c
from mipsasm import Asm
def innesco(n):
    a=Asm(0x8000f0a0); a.add(f"""
 li t2,0x8000f1f0
 lw t3,0(t2)
 nop
 addiu t3,t3,1
 sw t3,0(t2)
 addiu t4,zero,{os.environ.get("QUANDO","340")}
 bne t3,t4,via
 nop
 addiu sp,sp,-32
 sw a0,16(sp)
 sw a1,20(sp)
 sw ra,24(sp)
 jal 0x800185bc
 addiu a0,zero,{n}
 li t2,0x8000f1f4
 sw v0,0(t2)
 lw a0,16(sp)
 lw a1,20(sp)
 lw ra,24(sp)
 nop
 addiu sp,sp,32
via: j 0x801F3000
 nop
"""); b=a.build(); return ','.join('%x=%x'%(0x8000f0a0+i,struct.unpack_from('<I',b,i)[0]) for i in range(0,len(b),4))+',80011f0c=%x'%(3<<26|(0x8000f0a0>>2&0x3ffffff))
D=os.environ.get('DISCO','disco-unico/Devilman.cue')
for n in map(int,sys.argv[2:]):
    nome=f'uv{n}'; subprocess.run(['zsh','gira2.sh',L+D,os.environ.get('SEC','3'),nome,'2','20-26 START',sys.argv[1]],env=dict(os.environ,EXTRA=innesco(n),SALTA='0',FOGLIO='8x3'),capture_output=True)
    st=stato.leggi(L+f'prove/{nome}.mca'); spu=[b for v in st.values() for k,b in v.items() if len(b)==0x80000][0]; s,d=dati(n); r=stato.ram(L+f'prove/{nome}.mca')
    pz=[(i,d[i:i+512]) for i in range(0,len(d)-511,512) if len(set(d[i:i+512]))>20]; t=[i for i,b in pz if b in spu]; q=[i for i,b in pz if b in r]
    print(n,'settore',s,'recuperata' if 64470<=s<65513 else 'normale','risposta',struct.unpack_from('<Ii',r,0xf1f0),'pezzi',len(pz),'in memoria sonora',len(t),t[-1:],'in RAM',len(q),q[-1:],flush=True)
