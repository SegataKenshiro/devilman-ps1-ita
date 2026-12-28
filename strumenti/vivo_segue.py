"""vivo_segue.py <stanza> <secondi> : continua una prova di giro_vivo dallo stato finale, direzioni a ripetizione con cerchio ogni tanto"""
import sys,os,subprocess,struct,re
s=int(sys.argv[1]); sec=sys.argv[2]; sys.argv=['x',f'z{s}']; import giro_vivo as G
C='20-26 O'; f=60
while f<60+60*8*14:
    for n,_,_ in G.DIR: C+=f'; {f}-{f+42} {n}'; f+=60

f0=f'{G.O}/{s:03}.mca'; u=f'vs{s}'
subprocess.run(['zsh',G.Q+'/gira2.sh',f'{os.getcwd()}/disco-unico/Devilman.cue',sec,u,'0.5',C,f0],check=True,stdout=subprocess.DEVNULL,env=dict(os.environ,EXTRA=G.X,FOGLIO='8x6'))
os.replace(f'prove/{u}.mca',f0); os.replace(f'prove/{u}.png',f'{G.O}/{s:03}b.png'); G.esito(s)
