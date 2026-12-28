"""leggitr.py <serie> : stampa le trascrizioni (ripetizioni accorciate)"""
import json,wave,glob,os,sys,re
L=os.path.dirname(os.path.abspath(__file__))+'/../lavoro/voci/'
for f in sorted(glob.glob(L+f'tr/{sys.argv[1]}_*.json')):
    b=os.path.basename(f)[:-5];w=wave.open(L+f'wav/{b}.wav');d=w.getnframes()/w.getframerate();s=json.load(open(f))
    t='|'.join(f"{x['a']:.1f} {x['t'].strip()}" if len(s)>1 else x['t'].strip() for x in s)
    print(b.split('_')[1],f'{d:.1f}',re.sub(r'(.{1,6}?)\1{4,}',r'\1~',t))
