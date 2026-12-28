"""Prima prova in italiano: avviso iniziale, titolo del capitolo 1, messaggio del camino"""
from scritte import *
import scrivi as S
L=QUI+'/../lavoro/'; F=lambda p:bytearray(open(L+'file/'+p,'rb').read()); mod={}
def coppia(o1,t1,o2,t2,soglia,area,testo):
    a=np.concatenate([np.array(tim.immagine(t1)),np.array(tim.immagine(t2))],1)
    m=np.zeros(a.shape[:2],bool); y0,y1,x0,x1=area; m[y0:y1,x0:x1]=a[y0:y1,x0:x1].min(2)>soglia; m=dilata(m,3)
    im=testo(Image.fromarray(pulisci(a,m))); w=t1['px'] and tim.immagine(t1).width; im.save(L+'foto/prova-%d.png'%soglia)
    return rimetti(o1,t1,im.crop((0,0,w,240))),rimetti(o2,t2,im.crop((w,0,w+tim.immagine(t2).width,240)))
# avviso: due TIM dentro l'archivio HOPNTEX 0x6000
d=F('HDATA/HOPNTEX.BIN'); u,_=lz.apri(d,0x6000); a,b=0x17460,0x1eca0
n1,n2=coppia(u[a:],tim.leggi(u[a:]),u[b:],tim.leggi(u[b:]),170,(75,150,40,320),lambda i:scrivi(i,['Questo gioco contiene','scene violente e immagini','impressionanti'],font('Cabin-SemiBold',20),25,82,cx=160))
u=u[:a]+n1[:b-a]+n2; print('avviso',blocco(d,0x6000,u)); mod['HDATA/HOPNTEX.BIN']=bytes(d)
# titolo del capitolo
d=F('TDATA/EVEGRA.BIN'); o1,_=lz.apri(d,0xdc000); o2,_=lz.apri(d,0xe6800)
n1,n2=coppia(o1,tim.leggi(o1),o2,tim.leggi(o2),95,(25,95,25,180),lambda i:scrivi(i,['Capitolo 1','Akira Fudo'],font('Cabin-SemiBold',24),32,30,x=36,col=(150,150,150)))
print('titolo',blocco(d,0xdc000,n1),blocco(d,0xe6800,n2)); mod['TDATA/EVEGRA.BIN']=bytes(d)
# camino
d=F('TDATA/EVEMES.BIN'); o,_=lz.apri(d,0x27000); t=tim.leggi(o)
im=scrivi(Image.new('RGB',(256,32)),["C'è un camino.",'Sembra che nessuno lo usi da tempo.'],font('Cabin-SemiBold',14),16,-1,cx=128,col=(222,222,222)); im.save(L+'foto/prova-camino.png')
print('camino',blocco(d,0x27000,rimetti(o,t,im))); mod['TDATA/EVEMES.BIN']=bytes(d)
print('settori cambiati',S.applica(L+'originale/Devil Man (Japan) (Track 1).bin',L+'disco-prova/Devilman prova.bin',mod))
open(L+'disco-prova/Devilman prova.cue','w').write('FILE "Devilman prova.bin" BINARY\n  TRACK 01 MODE2/2352\n    INDEX 01 00:00:00\nFILE "Devilman traccia 2.bin" BINARY\n  TRACK 02 AUDIO\n    INDEX 00 00:00:00\n    INDEX 01 00:02:00\n')
