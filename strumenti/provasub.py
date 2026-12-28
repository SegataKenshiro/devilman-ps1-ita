"""Prova dei sottotitoli: prime battute del capitolo 1"""
import sottotitoli as T,scrivi as S,os,json,glob
from PIL import Image; import numpy as np
L=T.QUI+'/../lavoro/'
P=['Mio padre è morto.','Si è suicidato.','Si è cosparso di benzina e si è dato fuoco.','Cosa?','Il professor Asuka…','Il corpo carbonizzato di mio padre','pesava il doppio di quando era vivo.','Mio padre ha lasciato un\'eredità.']
d={i:[(0,9,T.impagina(t))] for i,t in enumerate(P)}
for i in range(8,271):d[i]=[(0,9,T.impagina(f'Voce numero {i}: qui andrà la traduzione della battuta, su due righe.'))]
b,a=T.costruisci({1:d,2:{i:[(0,9,f'Devilman, voce {i}')] for i in range(283)},3:{i:[(0,9,f'Silen, voce {i}')] for i in range(76)}})
x=T.settori(b,a);print('alto',len(a),'settori',len(x)//2048)
e=T.exe(open(L+'file/SLPS_022.75','rb').read(),len(x)//2048-4)
print(S.applica(L+'originale/Devil Man (Japan) (Track 1).bin',L+'disco-prova/Devilman prova.bin',{'SLPS_022.75':e},{T.LBA:x}))
Image.fromarray(T.FONT*17).resize((1024,256),0).save(L+'foto/font.png')
