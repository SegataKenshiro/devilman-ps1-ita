"""giro1b.py <resto> <secondi> [stanze]: capitolo 1 ITA, stanze non visitate da giro.py; porta 62 con destinazione cambiata, foglio in prove/c1-sNN.png"""
import sys,os,struct,subprocess,stato
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../lavoro')
re,sec=int(sys.argv[1]),sys.argv[2];ST=[int(v) for v in sys.argv[3:]] or [4,9,34,35,5,7,14,17,18,27,29,30,37]
R=stato.ram('prove/porta-ita.mca');T=0x800bd984;C={}
for i in range(99):
    e=struct.unpack_from('<ii2h4B2i6h',R,0xbd0cc+36*i);C.setdefault(e[7],(e[8],e[9],e[5]))
for n,s in enumerate(ST):
    if n%2!=re: continue
    x,z,d=C.get(s,(1500,-1500,0))
    ex=f'{T+12:x}={0x02|(d%4)<<8|s<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x}'
    q=subprocess.run(['zsh','../strumenti/gira.sh',os.getcwd()+'/disco-ita/Devilman ITA.cue',sec,f'c1-s{s:02d}','0.5','40-46 Q','prove/porta-ita.mca'],capture_output=True,text=True,env=dict(os.environ,EXTRA=ex))
    r=stato.ram(f'prove/c1-s{s:02d}.mca');print(s,'stanza ora',struct.unpack_from('<i',r,0x9ad0c)[0],'pos',[struct.unpack_from('<i',r,a)[0] for a in(0x9a738,0x9a740)],'testi',r[0x1f3400:0x1fd000]==R[0x1f3400:0x1fd000],q.stdout.split('\n')[-2:],flush=True)
