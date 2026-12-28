"""voci.py elenco | estrai <cartella> : i banchi VAB di SST*.B (una voce ciascuno)"""
import sys,os,struct,wave,glob
import numpy as np
F=[(0,0),(60,0),(115,-52),(98,-55),(122,-60)]
def banchi(d):
    s=0
    while s<len(d):
        if d[s:s+4]==b'pBAV':
            ver,vid,fs=struct.unpack_from('<III',d,s+4); ps,ts,vs=struct.unpack_from('<HHH',d,s+18)
            t=s+0x820; vg=s+0x820+ps*512; taglie=struct.unpack_from('<256H',d,vg); dati=vg+512
            yield dict(s=s,fs=fs,ps=ps,ts=ts,vs=vs,centro=d[t+4],fine=d[t+5],nota=(d[t+6],d[t+7]),lung=[x*8 for x in taglie[1:1+vs]],dati=dati)
            s=(s+fs+2047)//2048*2048
        else: s+=2048
def decodifica(b):
    out=[];a=c=0
    for i in range(0,len(b)-15,16):
        h=b[i];sh=min(h&15,12);k0,k1=F[min(h>>4,4)]
        for x in b[i+2:i+16]:
            for n in(x&15,x>>4):
                v=((n-16 if n>7 else n)<<12>>sh)+((a*k0+c*k1+32)>>6); v=max(-32768,min(32767,v)); c=a;a=v;out.append(v)
        if b[i+1]&1: break
    return np.array(out,np.int16)
if __name__=='__main__':
    for n in('SSTAKR','SSTAKRT','SSTDEV','SSTDEVT','SSTSLN'):
        d=open('file/SOUND/%s.B'%n,'rb').read(); B=list(banchi(d)); tot=sum(sum(b['lung']) for b in B)
        print(n,len(B),'banchi, voci',sum(b['vs'] for b in B),'ps/ts/centro',set((b['ps'],b['ts'],b['vs'],b['centro'],b['fine'],b['nota']) for b in B),'campioni',tot//16*28,'= min a 22050: %.1f'%(tot/16*28/22050/60))
        if sys.argv[1]=='estrai':
            for i,b in enumerate(B):
                w=wave.open('%s/%s_%03d.wav'%(sys.argv[2],n,i),'wb');w.setparams((1,2,22050,0,'NONE',''));w.writeframes(decodifica(d[b['dati']:b['dati']+b['lung'][0]]).tobytes());w.close()
