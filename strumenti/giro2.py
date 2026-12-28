"""Capitolo 2: porta Akira in ogni stanza (porta 0->1 spostata sotto i suoi piedi) e controlla blocchi e memoria dei sottotitoli.
uso: giro2.py <ita|eng> <da> <a> <passo> <resto>   esiti in lavoro/prove/giro2-<ling>/"""
import sys,os,struct,subprocess
import stato
L,da,a,passo,resto=sys.argv[1],*map(int,sys.argv[2:6])
B=os.path.abspath('../lavoro');OUT=f'{B}/prove/giro2-{L}';os.makedirs(OUT,exist_ok=True)
BASE='n2c' if L=='ita' else 'e2c'
r=stato.ram(f'{B}/prove/{BASE}.mca');T=0xef8ac
arr={}
for i in range(141):
    e=struct.unpack_from('<ii2h4B2i6h',r,T+36*i)
    if 0<=e[7]<54 and 50<=e[2]<=2000 and 50<=e[3]<=2000 and max(abs(e[8]),abs(e[9]))<60000: arr.setdefault(e[7],(e[8],e[9],e[5]))
h=lambda v:'%08x'%(v&0xffffffff)
for s in sorted(arr):
    if s<da or s>=a or s%passo!=resto: continue
    x,z,d=arr[s]
    ex=f'800ef8ac={h(2908)},800ef8b0={h(-2598)},800ef8b4=02580258,800ef8b8={s:02x}00{d&255:02x}00,800ef8bc={h(x)},800ef8c0={h(z)}'
    n=f'giro2-{L}-s{s:02d}'
    for prova in range(2):
        q=subprocess.run(['zsh','gira.sh',f'{B}/disco-{L}/Devilman {L.upper()}.cue','8',n,'0.5','60-66 Q; 1500-1506 Q; 1800-1900 SU; 2000-2006 Q',f'{B}/prove/{BASE}.mca'],env={**os.environ,'EXTRA':ex},capture_output=True,text=True)
        m=None
        if 'Duration' in q.stdout+q.stderr:
            try: m=stato.ram(f'{B}/prove/{n}.mca');break
            except Exception: pass
    for e in('png','mca','log'):
        if os.path.exists(f'{B}/prove/{n}.{e}'): os.replace(f'{B}/prove/{n}.{e}',f'{OUT}/s{s:02d}.{e}')
    if m is None: print(s,'NESSUNO STATO',q.stderr[-200:],flush=True);continue
    st,px,pz=[struct.unpack_from('<i',m,k)[0] for k in(0x9ad0c,0x9a738,0x9a740)]
    sub=[k for k in range(0x1f3000,0x1fe000) if m[k]!=r[k] and not 0x1f3380<=k<0x1f3390]
    dur=[l for l in (q.stdout+q.stderr).split('\n') if 'Duration' in l]
    print(s,'arrivo',(x,z),'ora stanza',st,(px,pz),'sottotitoli',len(sub),'font',m[0xbf80:0xdf80]==r[0xbf80:0xdf80],dur[-1:] ,flush=True)
