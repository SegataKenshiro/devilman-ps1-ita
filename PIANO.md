# Devilman (PlayStation, Bandai 2000, SLPS-02275): piano di traduzione
Stato al 28/12/2026: traduzione italiana e inglese COMPLETE, patch v1.0 in `patch/Italiano` e `patch/English`, verificate su copia pulita.
NON pubblicate: serve l'ok. Le sezioni sotto conservano le misure iniziali; dove differiscono vale questa parte.

## Esito (28/12/2026)
- Traccia 1 ITA: MD5 25a030bcca3bebc8a7abb842177c12af, CRC32 ca1d8f93. Traccia 1 ENG: MD5 8aec01a370885a39368184ebb17fdd97, CRC32 5b84d858. (`rifai_patch.py` rifà le patch DAI DISCHI: prima `costruisci.py` per ENTRAMBE le lingue.)
- Ricostruire: `python3 costruisci.py ita|eng`, poi `crea_patch.py`, verifica con `vcdiff.py` (in `strumenti`). Dopo ogni ricostruzione aggiornare le impronte nei LEGGIMI.
- Visti nel gioco: ITA avviso, menu, opzioni, comandi (non Devilman 2), inizio dei 3 capitoli e delle 2 versioni TV, inventario, crediti, schermata Silen. ENG avviso, menu, inizio dei 3 capitoli, gran parte dei crediti.
- Visti dopo, coi trucchi: cap. 1 135 punti (ITA+ENG); cap. 2 53 stanze (ITA+ENG), Jinmen e finale (ITA); cap. 3 finale e titoli (ITA+ENG); salvataggio e caricamento (ITA).
- NON provato: partita intera, enigmi, finale cap. 1 e versioni TV, scontri senza trucchi, console vera, altri emulatori, Delta Patcher/xdelta3, Redump, sincronia all'ascolto.
- Nomi dello staff: kanji con pronuncia (32 su 67 solo probabili, elencati nei LEGGIMI); titoli visti in tutte e tre le versioni, ITA+ENG.
- Resta in giapponese: logo e copyright del titolo, versi nel filmato della sigla, scritte dello scenario (texture non tutte guardate).
- Voci da riascoltare: AKR 55; DEV 44, 46, 110, 151, 222.
- Prima di scrivere "prima traduzione al mondo" serve un altro controllo.

## Disco (un solo disco, due tracce)
- Traccia 1: 184.702.560 byte, CRC32 2EF1C374, MD5 cfae8a0bad1d83189373bd7740002079, SHA-1 1b3f0219a9f564dcbdbca618a79fea5806fc5e7c
- Traccia 2 (audio): 31.810.800 byte, MD5 8483522734440137633acfa4fae7f19f
- Impronte non confrontate con Redump. Originali in `lavoro/originale` (sola lettura) e nei Download.

## Misure
- Nessun testo in chiaro: le scritte sono immagini TIM compresse (LZ, vedi `strumenti/lz.py`: il primo u16 conta i PEZZI, non i byte).
- TDATA/EVEMES.BIN: 98 immagini di messaggi e documenti, 90 diverse. Ognuna parte a inizio settore.
- TDATA/EVEGRA.BIN: 58 immagini; con testo: titoli dei 3 capitoli (piu' varianti e "fine"), foglio di pensieri di Akira, giornale.
- HDATA: avviso iniziale, istruzioni dei comandi (6 fogli), titoli di coda (4 fogli), risultati; menu e salvataggi gia' in inglese.
- Voci SENZA testo a schermo: SSTAKR 271, SSTDEV 283, SSTSLN 76 = 630 voci, circa 43 minuti (22.050 Hz).
  Seconda serie SSTAKRT 271 e SSTDEVT 279 = 550 voci, circa 36 minuti. Da capire quanto sia diversa dalla prima.
- Filmati: DEVIL_TV.STR (sigla, versi stampati nelle immagini) e REAL_ALL.STR (nessun testo nei fotogrammi guardati, uno ogni 4 s).
- Texture 3D (TEX0/TEX1/TCMT/TCAN): non ancora guardate tutte; possibili insegne.

## Sottotitoli
- FATTI e funzionanti: codice e testi a 0x801F3000, carattere a 0x8000BF80, caricati dai settori vuoti da LBA 78380. I punti sotto sono l'analisi iniziale.
- Il gioco carica le battute una alla volta. Caricatore verso 0x80018674: il numero della voce va in [[0x80076ae8]+0], il capitolo e' in [[0x80076af8]+8].
- Il gioco disegna gia' messaggi sopra la scena 3D, con sfondo trasparente.
- Fattibili secondo l'analisi, ma il codice non e' ancora scritto ne' provato. Restano da trovare: memoria libera sicura, momento di inizio/fine voce, aggancio del disegno.

## Prove
- Mednafen nascosto e muto: `strumenti/gira.sh <cue> <secondi> <nome> <fps> "<copione tasti>" [stato .mca]`. X = salto, O = passo furtivo, T = accucciarsi, Q = esamina.
- Visti nel gioco: avviso iniziale e messaggio del camino in italiano (`strumenti/prova.py`). Il titolo del capitolo 1 e' nel disco di prova ma non e' stato guardato nel gioco.
- Non provato: console vera, partita intera, altri emulatori.

## Nomi (confermati il 28/12/2026)
Akira Fudo, Ryo Asuka, professor Asuka, Miki Makimura, Silen (scelta di Alessio), Kaim, Jinmen, Gelmer, Agwel, Sacchan; "Demoni" per デーモン.

## Fasi
1. Prototipo dei sottotitoli su una scena. 2. Testi e grafica in italiano. 3. Tutti i sottotitoli in italiano. 4. Inglese dal giapponese. 5. Prove, patch, LEGGIMI/README.

## Idea dell'utente (28 dic 2026): comandi "moderni" al posto dei tank control
Dopo i test, come patch SEPARATA e facoltativa. Akira si gira verso la direzione premuta rispetto all'inquadratura.
Noto: posizione 0x8009a738/0x8009a740, angolo 0x801189aa (cap. 1; nel cap. 2 l'angolo NON è verificato).
Da trovare: angolo della telecamera; gestione dei cambi di inquadratura a tasto premuto; combattimenti e salti.
Primo passo: prototipo nel salotto del capitolo 1.
Trovato (28 dic, da confronto fra stati salvati): nel cap. 2 l'angolo è a 0x800fe602 (0 -> 896 con destra premuta; copie a 0x8010e66e/e7a2/e82e), posizione e stanza agli stessi indirizzi del cap. 1. Codice che scrive la posizione: 0x800190b8. Telecamera ancora da cercare.
Porte del cap. 2: tabella da 0x800ef8ac, voci da 36 byte come nel cap. 1; `strumenti/giro2.py` visita le stanze.

Vite (attuale, massimo segue): cap. 2 Akira/Devilman 0x8010e640 (19200), Jinmen 0x8010d678 (stanza 51), ultimo nemico 0x8010d188 (stanza 53); cap. 3 Devilman 0x8010cf08, Silen 0x8010ba50 (fase 1, stanza 54; a 8000 scatta la fase 2), 0x80116cb8 (fase 2, stanza 55; a 0 parte il finale). Togliere i trucchi al cambio di stanza: lasciati attivi rovinano la grafica.

## Prove del 28/12/2026, seconda parte
- Titoli a scorrimento del cap. 2 rivisti fino in fondo: ITA dopo la correzione (Regia doppiaggio, Ringraziamenti) ed ENG.
- Patch ITA rifatta e verificata sulla copia pulita.
- Cap. 1, stanze 4, 9, 34, 35, 5, 7, 14, 17, 18, 27, 29, 30, 37 caricate in ITA senza blocchi (strumenti/giro1b.py). In nessuna parte il finale: resta non provato. 7, 17, 18, 27, 29, 30 restano nere, motivo non verificato.
- Nomi dello staff: elenco in testo/nomi-staff.md, titoli con kanji e pronuncia dal 28/12 (vedi sottotitoli.py, grafica.py colonne e righe_tv).
- Indizio per il finale del cap. 1 (wiki devilman.fandom.com, da verificare): Akira e Ryo entrano nella "stanza terrificante", un grosso demone sfonda il muro, Akira si fonde con Amon e lo uccide. Versione TV: si sbloccherebbe finendo il gioco con voto C o superiore.
- Comandi moderni, requisito dell'utente (28/12/2026): devono essere un'opzione selezionabile da menu; i tank control originali restano. Da verificare: posto per una voce nella schermata delle opzioni e salvataggio della scelta.
- Vincolo dell'utente: tutto deve restare utilizzabile su CD (dimensione originale, EDC/ECC validi, nessuna lettura aggiuntiva durante il gioco).
- Comandi moderni, requisito dell'utente (28/12/2026): compatibili con la traduzione ITA ed ENG. Non usare 0x8000BF80-0x8000DF80, 0x801F3000-0x801FE800, CAR 0x80012cd8, gli agganci 0x80016770 e 0x80011f0c, i settori da LBA 78380. xdelta verifica il file di partenza: preparare una patch per ogni disco di partenza (originale, ITA, ENG) e provarle tutte nel gioco.
- Decisione dell'utente (28/12/2026): traduzione e comandi moderni separati finché si provano; quando funzionano bene insieme, patch unica per lingua, con i comandi sempre selezionabili da menu.
- Comandi moderni, letto nel codice (28/12/2026, non ancora provato): personaggio di Akira in PROG/AKRPRG.BIN (a 0x800b0000); [0x80076b20] = oggetto (+50 angolo 0-4095, +1334 stato); tasti tenuti 0x80076aac (su 1000, destra 2000, giù 4000, sinistra 8000), tasti appena premuti 0x80076ac0; telecamera [0x80076ae4] (+4/+8/+12 posizione, +28/+30 angoli, matrice fatta da 0x800190f4). Idea: prima dell'aggiornamento di Akira, girare l'angolo verso la direzione relativa alla telecamera e sostituire i tasti con "su". Da capire: cambio d'inquadratura a tasto tenuto, mira, casse da spingere, forma Devilman, capitolo TV.
- Comandi moderni, aggancio: 0x800b02fc CREA Akira e registra la funzione 0x800b0700, eseguita a ogni fotogramma (letto nel codice).
- Comandi moderni, PROTOTIPO RIUSCITO (28/12/2026, 13:00): strumenti/moderni.py + diario.py, solo memoria dell'emulatore (`EXTRA="$(python3 moderni.py)"`, stato porta-ita.mca), aggancio 0x800b09ec. Akira, cap. 1, una stanza: 6 direzioni giuste (diario + foto/mod1.png), visuale di partenza tenuta al cambio d'inquadratura finche' non cambia la direzione. Corsa e altri tasti non provati.
- Comandi moderni, da fare: forma Devilman (DEVILPRG) e cap. 3; schivate col doppio tocco (ora spente nel prototipo); corsa, mira, porte, casse, scale; voce nel menu Option e salvataggio della scelta; caricamento dal disco senza letture durante il gioco; patch per originale, ITA, ENG. Zona 0x8000f08c-0x80010000 vuota in tutti i 165 stati (usata dal prototipo).
- Comandi moderni, PROVA 1 PRONTA (28/12/2026): patch separate in `patch-comandi-prova/` (si applicano SOPRA la traccia 1 tradotta v1.0; ITA MD5 a46ff1b918403f004a1a19f0a7d2e458, ENG 3e7f618f472807f3bd716464ff93103b; 27/26 settori, EDC/ECC ok). Patch definitive della traduzione non toccate. Niente pubblicato.
  - Codice: `strumenti/moderni.py` nel blocco 0x801F3000; `costruisci.py ita|eng moderni` -> `lavoro/disco-*-moderni`; `patch_comandi.py`; prove con `ganci.py`, `diario2.py`, `salva_mod.py`. Agganci: Akira 0x800b09ec, Devilman 0x800bcb98, Option 0x800b3834, salvataggio MCDPRG file 0x194c (bit 3 delle opzioni) e caricamento 0x1c7c.
  - Provato: menu ITA/ENG, partita nuova (ENG), salvataggio+riavvio+caricamento (ITA), Akira cap. 1 e cap. 2, lotte con Silen cap. 3, corsa, salto (X), L1, una porta, cambio inquadratura; classico identico al disco senza patch in 3 situazioni; agganci letti dal disco nei cap. 2, 3 e TV 1, 2.
  - NON provato: partita intera, casse, scale, armi e mira, lotte del cap. 2, gioco nella versione TV, scena speciale di AKRPRG2.BIN (croce letta a parte), console vera, Delta Patcher. Schivate col doppio tocco di Akira spente in modalita' moderna. Il disco giapponese originale non ha una patch dei comandi.
- Comandi moderni, PROVA 2 PRONTA (28/12/2026): `patch-comandi-prova/` (sopra la traccia 1 tradotta v1.0; ITA MD5 3091d82372fb77f794c216f843979457, ENG 1d1c12572e274a9f2dcddca7db0f3ec8; EDC/ECC ok). La prova 1 e' in `lavoro/comandi-prova1/`. SOSTITUISCE quanto scritto sopra per la prova 1. Niente pubblicato.
  - Aggiunto: croce moderna anche accucciato, appeso, con le casse, L2/R2; colpi in avanzata; R2 tenuto con Akira = comandi classici (schivate); scatto solo ripetendo la stessa direzione.
  - Difetto trovato e corretto durante il giro (mai uscito): SELECT non trasformava, perche' mcolpi tagliava i 16 bit alti dei tasti (0x40000 = trasformazione, 0x10000/20000/80000 altre mosse).
  - Per trasformarsi nelle prove: byte gs+123 = 1 (8009ad78=01000000), SP almeno a meta', SELECT dopo il fotogramma 300. Appigli del cap. 1: stanze 4, 31, 33, 38, 39.
  - AKRPRG2.BIN e' un nemico: non legge i tasti, nessuna scena speciale. Provato e non provato: vedi testo/leggimi-comandi-ita.txt.

## Patch unica, PROVA 1 PRONTA (28/12/2026)
- Richiesta dell'utente: inglese di partenza, lingua e comandi (classici/moderni) dal menu Option, un solo disco. In `patch-unica/`, dal bin GIAPPONESE; traccia 1 risultante MD5 52a53ff3b94099679e0ed399c9546499, 184.702.560 byte, 1263 settori, EDC/ECC ok. Niente pubblicato. `patch/` e `patch-comandi-prova/` non toccate.
- Strumenti: `unica.py` (costruisce), `verifica_unica.py`, `unica_leggimi.py` + `unica_patch.py`; prove: `unica_prove.sh` (3, 9, f capitoli; 6, c versione TV; 18 titoli TV), `unica_voci.py`, `unica_salva.py`, `stato_unico.py`, `controlla_ram.py`, `giro_unico.py`, `confronta_giri.py`.
- Spazio: 28 voci TV doppie (SSTDEVT 221-248) lette dalla copia in SSTDEV; 876 settori su 1043 usati dalla seconda lingua. Exe 456/460 byte, codice comune 6088/6144.
- Difetti trovati e corretti: programmi PROG/*.BIN letti sempre in inglese (non passano da 0x800468a4); etichetta doppia; comandi che tornavano a "classico" dopo il ritorno al titolo (c'e' ancora nella prova 2 separata).
- La schermata finale aspetta CERCHIO, come nell'originale. Lista oggetti: a 0x8010d63c dopo un caricamento, 0x80117bec nello stato icasa2.
- Provato e non provato: vedi testo/prove-unica-ita.txt. Restano: partita intera, console vera, CD masterizzato, Delta Patcher/xdelta3.
- 28/12, sera: le 15 stanze del cap. 2 "non riuscite" erano un limite della prova (scene parlate, demoni che uccidevano il personaggio fermo). Rifatte con `giro_vivo.py` / `vivo_segue.py` (energia bloccata, solo i momenti in cui si muove): 8 direzioni su 8 in tutte e 15, quindi 53 su 53. Patch invariata. Stanza 1: "Quanto sangue..." aspetta cerchio anche nel gioco giapponese (stato jp2c.mca). pilota.py regge al massimo 250 voci.
- 28/12, notte: giocatore automatico `lottatore.py` (gira dentro il gioco, energia vera, croce rispetto alla telecamera) e `lotte.sh`. Partenza: stati di vivo-ita-1, SP iniziali portati a 0x15f8 una volta. Devilman = 0x8010e850 vale 0x17 (umano 0x14); 0x8010e988 NON e' affidabile. SP attuali 0x8010e648. Boss: 23 0x8010d668 (48000), Zan 38 0x8010d770 (96000).
  - Jinmen, danni prima del Game Over (3 ritmi): moderno 50.880 / 22.080 / 13.440 su 112.000; classico 16.320 / 11.520 / 11.520. Nessun boss battuto, ne' in moderno ne' in classico. Un "nemico a 0" dopo un Game Over e' il ricaricamento, non una vittoria: guardare sempre il diario.
  - Demoni comuni cap. 2 (7 stanze x 2 giri): moderno 9 vinti, 1 perso, 4 non finiti; classico 7 vinti, 1 perso, 6 non finiti. Stanze 33 e 40: caduto solo uno dei due demoni (gli "a zero" erano oggetti riusati).
- 29/12: PUBBLICATA v1.0 beta (ok di Alessio: "Github e sito"). Pubblico `SegataKenshiro/devilman-ps1-multi-patch` (release v1.0-beta), privato `devilman-ps1-ita` (strumenti, testi, note). Sito: migrazione 0074 in `~/Downloads/segata-kenshiro-php`, pagine /fan-translations/devilman-playstation e -english. Testi GitHub in `github/`. Disco invariato (MD5 52a53ff3). Da provare: Delta Patcher/xdelta3, partita intera, boss, console vera.
- 29/12: Delta Patcher 3.1.6 (Mac) provato con la patch scaricata da GitHub su una copia della traccia 1: "Patch successfully applied!", MD5 52a53ff3 giusto. Attenzione: modifica direttamente il file scelto (nessun file nuovo). README, LEGGIMI e release online dicono ancora "non provato": da correggere con l'ok di Alessio. xdelta3 da terminale ancora non provato.
- 29/12: con l'ok di Alessio aggiornati README, LEGGIMI, release (stesso tag v1.0-beta, zip rifatto: 2.827.158 byte, SHA-256 a81ed025…) e sito (migrazione 0075) con l'esito di Delta Patcher. Patch invariata. La riga sopra "da correggere" è chiusa.
- 29/12: FIRMA SUL TITOLO, versione di PROVA v1.1 beta in `patch-unica-prova/` (NON pubblicata, serve l'ok). `grafica.firma()`: "©2026 Segata Kenshiro English/Italian Translation" sotto i copyright, negli stessi due pezzi (gruppo 0x5654 di OPNPRG, foglio HOPNTEX 0, 24482/24576 byte). Traccia 1 risultante MD5 6b177f21ddc953e11a2f20bf20bf0535, SHA-1 b33e277d2aa583d9b49241a859609660fa284b6e, CRC32 0b484c97; patch 2.811.761 byte. Vista in Mednafen in inglese e in italiano. Il gioco perde una colonna dove due pezzi si toccano: giuntura in uno spazio vuoto. `lavoro/disco-unico` ora e' la v1.1 di prova; la v1.0 beta pubblicata e' in `lavoro/disco-unico-beta`. `unica_patch.py` scrive in `patch-unica-prova`. Immagini: `lavoro/foto/titolo-firma-*.png`. Per provare in italiano: stato salvato PRIMA che il gioco carichi le immagini + EXTRA 80012e58=1.
- 29/12: PUBBLICATA v1.1 beta con la firma sul titolo (ok di Alessio: "Sì, pubblica"). Release `v1.1-beta` (zip 2.863.992 byte, SHA-256 d2b1dece…; patch SHA-1 22b39d3a…), sito con la migrazione 0078. Delta Patcher 3.1.6 provato anche con la v1.1: MD5 6b177f21 giusto. `patch-unica/` = v1.1; la v1.0 e' in `lavoro/patch-unica-v1.0-beta`. Tolta `patch-unica-prova/`. Romhacking: Alessio ha chiesto se metterla li' piu' avanti; non pubblicata, serve l'ok.
- 29/12: ROMHACKING.NET, due moduli compilati nel Chrome di Alessio e NON inviati (serve il suo ok): gioco e traduzione unica ENG/ITA (scheda sola, scelta di Alessio). Testi e immagini 320x240 in `romhacking/`; immagini anche nello Scratchpad del sito, numeri 105041-105050, cancellate dal sito dopo 24 ore se non usate. `strumenti/schermo.py` = schermata vera da uno stato .mca.
- 29/12, ROMHACKING.NET: il gioco l'ha inviato Alessio (in coda). La traduzione NON e' inviata: il campo Game accetta solo giochi gia' approvati ("Devilman" su PlayStation: No results found). Non inviarla sotto Hokuto no Ken (gameid 6221, usato nell'anteprima). Scheda unica ENG/ITA, versione "1.1" senza "beta" (scelta di Alessio); GitHub e sito dicono ancora v1.1 beta. Quando il gioco e' approvato: scegliere Devilman dal menu a tendina, ricaricare le immagini se passate 24 ore, chiedere l'ok, inviare. Titolo alternativo giusto: Debiruman.
- 29/12: VIA «BETA» (ok di Alessio). GitHub: release rinominata `v1.1`, zip `Devilman-PS1-ENG-ITA-v1.1-Segata-Kenshiro.zip` (2.863.965 byte, SHA-256 8cf3110f…), patch identica (SHA-1 22b39d3a…), etichetta v1.1-beta tolta; la release v1.0-beta resta come storico. Sito: migrazione 0079. Romhacking: il link della scheda e' la pagina inglese del sito, non GitHub (scelta di Alessio).
