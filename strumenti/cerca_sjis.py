#!/usr/bin/env python3
"""Cerca stringhe Shift-JIS con kana nei file: cerca_sjis.py <cartella> -> conteggi; con un secondo argomento stampa le stringhe dei file che lo contengono nel nome"""
import sys,os,re
R=re.compile(rb'(?:[\x81-\x84\x88-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]|[\x20-\x7e\n]){4,}')
def buone(d):
    for m in R.finditer(d):
        try: s=m.group().decode('cp932')
        except UnicodeDecodeError: continue
        k=sum('\u3041'<=c<='\u30fe' for c in s); a=sum(ord(c)>127 for c in s)
        if k>=3 and k*2>=a and a*2>=len(s): yield m.start(),s
for r,_,ff in os.walk(sys.argv[1]):
    for f in sorted(ff):
        if f.startswith('._') or 'raw2352' in f or f.startswith(('SST','SBGM','SEVAB')): continue
        b=list(buone(open(os.path.join(r,f),'rb').read()))
        if len(sys.argv)>2:
            if sys.argv[2] in f: [print(hex(o),repr(s)) for o,s in b]
        elif b: print(f'{len(b):5} stringhe {sum(len(s) for _,s in b):7} caratteri  {f}   es. {b[0][1][:40]!r} {b[len(b)//2][1][:40]!r}')
