"""uno.py <ling> <punto> <uscita> "<tasti dopo il fotogramma 280>" <secondi> [fps]: un solo punto del giro, con tasti a scelta."""
import sys,os,subprocess
l,n,u1,k,sec=sys.argv[1:6];fps=(sys.argv[6] if len(sys.argv)>6 else '2');sys.argv=['giro',l]
import giro
s,i,m,x,z,b,h,d,_=giro.P[int(n)];T=0x800bd984
ex=f'{T+12:x}={0x02|(d%4)<<8|i<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x}'
subprocess.run(['zsh','../strumenti/gira.sh',f'{os.getcwd()}/disco-{l}/Devilman {l.upper()}.cue',sec,u1,fps,'40-46 Q; '+k,giro.st],env=dict(os.environ,EXTRA=ex))
