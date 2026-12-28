import sys,os,subprocess,json
modo=sys.argv[1];sys.argv=['giro','ita']
import giro
s,i,m,x,z,b,h,d,_=giro.P[0];T=0x800bd984;L=os.path.abspath('../lavoro')
ex=f'{T+12:x}={0x02|(d%4)<<8|i<<24:08x},{T+16:x}={x&0xffffffff:08x},{T+20:x}={z&0xffffffff:08x},%x=%s'%(json.load(open(L+'/moderni-ita.json'))['mvar'],modo)
st=giro.st if os.path.isabs(giro.st) else L+'/'+giro.st
subprocess.run([sys.executable,'/Volumes/DATA/Traduzioni/Devilman PlayStation/strumenti/aggiorna_stato2.py',st,L+'/disco-ita-moderni/Devilman ITA.bin',L+f'/prove/ksal{modo}.mca'],check=True)
subprocess.run(['zsh','/Volumes/DATA/Traduzioni/Devilman PlayStation/strumenti/gira.sh',L+'/disco-ita-moderni/Devilman ITA.cue','9',f'msal{modo}','1','40-46 Q; 280-286 Q; 400-405 SX; 440-446 O; 700-706 O; 900-906 O; 1100-1106 O; 1300-1306 O; 1500-1506 O',L+f'/prove/ksal{modo}.mca'],env=dict(os.environ,EXTRA=ex))
