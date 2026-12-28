import sys,os,subprocess
l,modo,nome=sys.argv[1:4]; sys.argv=['giro',l]; import giro, stato_unico
Q=os.path.dirname(os.path.abspath(__file__)); L=Q+'/../lavoro'; s,i,m,x,z,b,h,d,_=giro.P[0]; T=0x800bd984
ex=f'{T+12:x}={0x02|(d%4)<<8|i<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x}'
st=giro.st if os.path.isabs(giro.st) else L+'/'+giro.st; print(stato_unico.fai(st,l,L+f'/prove/k{nome}.mca',int(modo)))
subprocess.run(['zsh',Q+'/gira2.sh',L+'/disco-unico/Devilman.cue','8',nome,'0.8','40-46 Q; 280-286 Q; 400-405 SX; 440-446 O; 700-706 O; 900-906 O; 1100-1106 O; 1300-1306 O; 1500-1506 O',L+f'/prove/k{nome}.mca'],env=dict(os.environ,EXTRA=ex,SALTA='0',FOGLIO='6x5'))
