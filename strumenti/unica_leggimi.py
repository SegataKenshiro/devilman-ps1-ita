"""unica_leggimi.py : compone i testi della patch unica dai LEGGIMI v1.0 e dai testi dei comandi; prove in testo/prove-unica-*.txt"""
import os
Q=os.path.dirname(os.path.abspath(__file__))+'/../'; R=lambda p:open(Q+p,encoding='utf8').read()
def tra(t,a,b): i=t.index(a); return t[i:t.index(b,i)].rstrip()+'\n'
I=R('patch/Italiano/LEGGIMI.txt'); E=R('patch/English/README.txt'); CI=R('testo/leggimi-comandi-ita.txt'); CE=R('testo/leggimi-comandi-eng.txt')
ita='''DEVILMAN (PlayStation, Bandai, 2000) - INGLESE + ITALIANO, v1.1 BETA
=============================================================
Lingua e comandi (classici o moderni) a scelta, su un solo disco
(C)2026 Segata Kenshiro English/Italian Translation
@NOVITA

'''+tra(I,"Cos'è\n",'Cosa serve\n').replace('Una patch che traduce in italiano,','Una patch che traduce in inglese e in italiano,')+'''
Lingua e comandi si scelgono nel menu
-------------------------------------
Il gioco parte in inglese con i comandi classici. Nel menu Option ci sono due righe nuove:
- Language / Lingua: English o Italiano. Cambia subito, senza riavviare.
- Movement / Movimento: Classic o Modern (Classico o Moderno).
Vai sulla riga e premi sinistra, destra o cerchio. Le due scelte finiscono nella memory card con le altre opzioni: caricando la
partita tornano da sole.
Si cambiano solo dal menu iniziale, non durante la partita. Dopo aver spento la console senza caricare un salvataggio si
riparte in inglese. I menu del gioco restano in inglese, come nell'originale.

'''+tra(CI,'Cosa cambia in modalità moderna\n','Limiti\n')+'''- Se tieni premuta una direzione quando cambia l'inquadratura, continui dritto finché non cambi direzione.

'''+tra(I,'Cosa serve\n','Come si applica\n')+'''Parti dal disco GIAPPONESE originale, mai da un disco già modificato.

'''+tra(I,'Come si applica\n','Risultato atteso').replace('traccia 1 in italiano.bin','traccia 1 modificata.bin')+'''
Risultato atteso (traccia 1)
----------------------------
  dimensione  184.702.560 byte (la stessa: entra su un normale CD)
@RISULTATO
Se le impronte non coincidono, il disco di partenza non è quello giusto.

@PROVE
'''+I[I.index('Limiti conosciuti\n'):]
eng='''DEVILMAN (PlayStation, Bandai, 2000) - ENGLISH + ITALIAN, v1.1 BETA
=================================================================
Language and controls (classic or modern) of your choice, on a single disc
(C)2026 Segata Kenshiro English/Italian Translation
@NOVITA

'''+tra(E,'What it is\n','What you need\n').replace('into English,','into English and Italian,')+'''
Language and controls are chosen in the menu
--------------------------------------------
The game starts in English with the classic controls. The Option menu has two new rows:
- Language: English or Italiano. It changes at once, no restart needed.
- Movement: Classic or Modern.
Move to the row and press left, right or Circle. Both choices are saved to the memory card with the other options and come back
when you load the game.
They can be changed only from the main menu, not during play. If you switch the console off and do not load a save, the game
starts in English again. The game menus stay in English, as in the original.

'''+tra(CE,'What changes in modern mode\n','Limits\n')+'''- If you hold a direction while the camera angle changes, you keep going straight until you change direction.

'''+tra(E,'What you need\n','How to apply\n')+'''Start from the original JAPANESE disc, never from an already modified one.

'''+tra(E,'How to apply\n','Expected result').replace('track 1 in English.bin','patched track 1.bin')+'''
Expected result (track 1)
-------------------------
  size    184,702,560 bytes (unchanged: it fits on a normal CD)
@RISULTATO
If the checksums do not match, the source disc is not the right one.

@PROVE
'''+E[E.index('Known limitations\n'):]
def cambia(t,a,b): assert t.count(a)==1,a; return t.replace(a,b)
ita=cambia(ita,'e applica la patch. Oppure da terminale:','e applica la patch. Usa la COPIA:\n   Delta Patcher (3.1.6 su Mac) non crea un file nuovo, modifica quello che scegli. Oppure da terminale:')
ita=cambia(ita,'3. Dai al file ottenuto','3. Se hai usato xdelta3, dai al file ottenuto')
eng=cambia(eng,'and apply the patch. Or, from a terminal:','and apply the patch. Use the COPY:\n   Delta Patcher (3.1.6 on Mac) does not create a new file, it changes the one you choose. Or, from a terminal:')
eng=cambia(eng,'3. Give the resulting file','3. If you used xdelta3, give the resulting file')
ita=cambia(ita,'@NOVITA','\nNovita\' della v1.1: la firma della traduzione sotto i copyright del titolo. Il resto del gioco e\' uguale alla v1.0 beta.\nSe hai gia\' la v1.0, applica questa patch al disco giapponese originale, non a quello gia\' tradotto.'.replace("Novita'",'Novità').replace("e' uguale",'è uguale').replace("gia'",'già'))
eng=cambia(eng,'@NOVITA','\nNew in v1.1: the translation credit under the copyrights on the title screen. The rest of the game is the same as v1.0 beta.\nIf you already have v1.0, apply this patch to the original Japanese disc, not to the translated one.')
for n,t in(('ita',ita),('eng',eng)): open(Q+f'testo/leggimi-unica-{n}.txt','w',encoding='utf8').write(t.replace('@PROVE',R(f'testo/prove-unica-{n}.txt').rstrip()+'\n'))
