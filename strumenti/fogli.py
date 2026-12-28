"""fogli.py <file.BIN> <cartella>: una PNG per ogni TIM compressa + controllo andata/ritorno sui primi blocchi"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lz,tim
d=open(sys.argv[1],'rb').read(); os.makedirs(sys.argv[2],exist_ok=True); n=v=s=0; visti={}
while s<len(d):
    try:
        o,f=lz.apri(d,s); t=tim.leggi(o); assert t['fine']==len(o)
    except Exception: s+=2048; continue
    n+=1; u='' if o not in visti else ' = %x'%visti[o]; visti.setdefault(o,s)
    if v<6:
        c=lz.chiudi(o); assert lz.apri(c)[0]==o; v+=1; print('andata/ritorno ok: gioco',f-s,'nostro',len(c))
    tim.immagine(t).save('%s/%06x.png'%(sys.argv[2],s))
    print('%06x %5d byte su %5d  %dbpp %dx%d%s'%(s,f-s,(f-s+2047)//2048*2048,t['bpp'],t['w']*16//t['bpp'],t['h'],u)); s=(f+2047)//2048*2048
print('immagini',n,'diverse',len(visti))
