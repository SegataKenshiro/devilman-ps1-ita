"""mappa.py: prova a ogni settore di ogni file se inizia un blocco LZ, e cosa contiene; anche i blocchi in fila"""
import sys,os,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lz,tim
for f in sys.argv[1:]:
    d=open(f,'rb').read(); print('==',f,len(d)//2048,'settori'); s=0
    while s<len(d):
        try:
            o,fi=lz.apri(d,s); assert len(o)>=64 and fi-s>40
        except Exception: s+=2048; continue
        try: t=tim.leggi(o); r='TIM %dbpp %dx%d in (%d,%d) clut %s resto %d'%(t['bpp'],t['w']*16//t['bpp'],t['h'],t['x'],t['y'],t['cl'] and (t['cl']['x'],t['cl']['y'],t['cl']['w'],t['cl']['h']),len(o)-t['fine'])
        except Exception as e: r="altro "+o[:16].hex()
        print('%6x %6d->%7d %s'%(s,fi-s,len(o),r)); s=(fi+2047)//2048*2048
