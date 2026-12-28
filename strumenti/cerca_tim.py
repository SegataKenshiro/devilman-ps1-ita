"""cerca_tim.py <file> <prefisso>: TIM in chiaro (ogni 4 byte) e dentro blocchi LZ a inizio settore; salva fogli"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lz,tim,re
from PIL import Image,ImageDraw
d=open(sys.argv[1],'rb').read(); r=[]
def scava(b,nome):
    for m in re.finditer(rb'\x10\0\0\0[\x00\x01\x02\x08\x09]\0\0\0',b):
        try:t=tim.leggi(b,m.start());im=tim.immagine(t)
        except Exception:continue
        if im.width<8:continue
        r.append(('%s+%x %db %dx%d@%d,%d'%(nome,m.start(),t['bpp'],im.width,im.height,t['x'],t['y']),im))
scava(d,'')
s=n=0
while s<len(d):
    try:
        if not d[s+2:s+12].strip(b'\0'):raise ValueError
        o,f=lz.apri(d,s,400000);assert len(o)>200 and f-s>60
        k=len(r);scava(o,'z%x'%s);n+=1
        if len(r)>k:s=(f+2047)//2048*2048;continue
    except Exception:pass
    s+=2048
print(sys.argv[1],'TIM',len(r),'blocchi lz',n)
W,H=1560,1500;x=y=wc=k=0;S=None
for t,i in r:
    if S is None:S=Image.new('RGB',(W,H),(60,0,60))
    if y+i.height+12>H:y=0;x+=wc+4;wc=0
    if x+max(i.width,130)>W:S.save('%s%d.png'%(sys.argv[2],k));k+=1;S=Image.new('RGB',(W,H),(60,0,60));x=y=wc=0
    ImageDraw.Draw(S).text((x,y),t,fill=(255,255,0));S.paste(i,(x,y+11));y+=i.height+12;wc=max(wc,i.width,130)
if S:S.save('%s%d.png'%(sys.argv[2],k));print('fogli',k+1)
