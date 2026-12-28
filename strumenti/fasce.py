"""fasce.py <ling> <uscita.png>: dal giro, per ogni punto, la foto con piu' testo (solo la fascia dei messaggi)."""
import sys,glob,os
from PIL import Image,ImageDraw
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))+f'/../lavoro/prove/giro-{sys.argv[1]}');out=[]
for f in sorted(glob.glob('*.png')):
    im=Image.open(f).convert('RGB');c=[im.crop((240*(i%8),180*(i//8),240*(i%8)+240,180*(i//8)+180)) for i in range(48)]
    v=[i for i in range(11,48) if np.asarray(c[i]).mean()>1.2] or [14]
    out.append((f,c[max(v,key=lambda i:(np.asarray(c[i]).min(2)[100:178]>150).sum())]))
S=Image.new('RGB',(8*240,17*70));d=ImageDraw.Draw(S)
for k,(f,m) in enumerate(out):
    S.paste(m.crop((0,122,240,178)),(k%8*240,k//8*70+12));d.text((k%8*240+4,k//8*70),f[:3],fill=(255,255,0))
S.save(sys.argv[2])
