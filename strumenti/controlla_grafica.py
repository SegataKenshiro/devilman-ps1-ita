import sys
from grafica import *
ling=sys.argv[1]; m,o,c=tutto(ling)
F2=Image.new('RGB',(1320,1010),(60,0,60));x=y=0
for i in o:
    if x+i.width>1320:x=0;y+=245
    F2.paste(i,(x,y));x+=i.width+4
F2.save(L+f'lavoro/foto/titoli-{ling}.png');F3=Image.new('RGB',(1040,256))
for i,k in enumerate(c):F3.paste(c[k],(i*260,0))
F3.save(L+f'lavoro/foto/crediti-{ling}.png')
for k,v in m.items(): assert len(v)==len(F(k)),k
print('ok',list(m))
