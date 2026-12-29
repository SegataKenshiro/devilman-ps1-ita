# Devilman (PlayStation) — English / Italian

🇮🇹 [Leggi in italiano](#italiano)

One patch, two languages for **Devilman** (PlayStation, Bandai, 2000, SLPS-02275), released only in Japan.
Pick English or Italian from the **Option** menu, and there you also pick the controls: the original
tank controls or modern ones.

2026 Hack & Translation Segata Kenshiro.

> ⚠️ **This is a beta (v1.1 beta, 29 December 2026).** Tested in the Mednafen emulator only, on selected
> parts of the game: no full playthrough and no real hardware yet. Keep a backup of your saves.
> Reports are welcome in the [Issues](../../issues).

Download it from the [Releases](../../releases) page or from the [`patch`](patch) folder.

| | | |
|---|---|---|
| ![Title screen](immagini/01-title.png) | ![Language option](immagini/02-language-eng.png) | ![Opzioni in italiano](immagini/03-lingua-ita.png) |
| ![Subtitles](immagini/04-dialogue-eng.png) | ![Sottotitoli](immagini/05-dialogo-ita.png) | ![Chapter 1](immagini/06-chapter-eng.png) |
| ![Silen](immagini/07-silen-eng.png) | ![Akira e Sacchan](immagini/08-sacchan-ita.png) | ![Jinmen](immagini/09-jinmen.png) |

## What you need

Your own dump of the Japanese disc as a two-track `.cue`/`.bin` image. It is not included, and never will
be. The patch changes **Track 1** only:

| Track 1 | Original | Patched |
|---|---|---|
| Size | 184,702,560 bytes | 184,702,560 bytes |
| CRC32 | `2EF1C374` | `0B484C97` |
| MD5 | `CFAE8A0BAD1D83189373BD7740002079` | `6B177F21DDC953E11A2F20BF20BF0535` |
| SHA-1 | `1B3F0219A9F564DCBDBCA618A79FEA5806FC5E7C` | `B33E277D2AA583D9B49241A859609660FA284B6E` |

## How to apply

1. Make a backup copy of the disc folder.
2. Apply the `.xdelta` file to Track 1 **of the copy** with Delta Patcher. It does not create a new file: it changes
   the one you choose. Or use `xdelta3` from a terminal, which writes a new file:

```
xdelta3 -d -s "Devil Man (Japan) (Track 1).bin" "Devil Man (Japan) (Track 1) [English + Italian v1.1 beta Segata Kenshiro].xdelta" "new.bin"
```

3. Check the result against the table above. If you used `xdelta3`, give the new file the name of the original Track 1. The `.cue` and
   Track 2 stay as they are.
4. Open the `.cue`.

I tested it with Delta Patcher 3.1.6 on Mac and the result is correct. I haven't tried `xdelta3` from a terminal yet:
if the checksums match, it worked.

## What it does

- Subtitles for the spoken lines, which have no text at all in the original: 574 voice clips.
- The messages shown while exploring, the diary, the report and the newspaper are translated.
- So are the inventory, the controller descriptions, chapter titles, staff roll and final screen.
- The TV version of chapters 1 and 2 is translated too.
- **Language** and **Movement** (Classic or Modern) are new rows in the Option menu, saved with the other options.
- The voices stay in Japanese, and the disc stays the same size.

With modern controls you push the d-pad where you want to go on screen. All the details are in
[`patch/README.txt`](patch/README.txt).

## Not translated

- The title logo and the original copyright line, and the menus, which are already in English.
- The song lyrics burned into the TV movie.
- Signs and posters in the scenery.

## Known limits

- The voices were transcribed from the audio: some shouted lines may be inaccurate.
- 32 of the 67 staff names are only probable readings. They are listed in the readme.
- Language and controls can be changed only from the main menu, not during play.
- With modern controls I tested movement in 28 rooms of chapter 1 and 53 of chapter 2, and fights against
  ordinary demons. No boss has been beaten with this patch yet: my automatic player lost with both control types.

## Versions

- **v1.1 beta** (29 December 2026): the translation credit is now on the title screen, under the original
  copyrights. The rest of the game is the same. If you have v1.0, apply this patch to the original Japanese
  disc, not to the translated one.
- **v1.0 beta** (29 December 2026): first public release.

## Credits

2026 Hack & Translation Segata Kenshiro. Font: Cabin (Impallari Type, SIL Open Font License).

Unofficial, free fan work. Do not sell it and do not share patched discs: share only this patch.
Devilman belongs to Go Nagai and Dynamic Planning, the game to Bandai.

---

## Italiano

Una sola patch, due lingue per **Devilman** (PlayStation, Bandai, 2000, SLPS-02275), uscito solo in Giappone.
Dal menu **Option** scegli inglese o italiano, e lì scegli anche i comandi: quelli originali «a carro armato»
oppure quelli moderni.

> ⚠️ **È una beta (v1.1 beta, 29 dicembre 2026).** Provata solo nell'emulatore Mednafen e su parti scelte del
> gioco: mancano una partita intera e la console vera. Tieni una copia dei salvataggi. Segnalazioni
> benvenute nelle [Issues](../../issues).

### Cosa serve

La tua copia del disco giapponese in formato `.cue`/`.bin` a due tracce. Non è inclusa e non lo sarà mai. La
patch cambia solo la **traccia 1**: i codici di controllo sono nella [tabella qui sopra](#what-you-need).

### Come applicare

1. Fai una copia della cartella del disco.
2. Applica il file `.xdelta` alla traccia 1 **della copia** con Delta Patcher. Non crea un file nuovo: modifica
   quello che scegli. Oppure usa `xdelta3` da terminale, che scrive un file nuovo (il comando è
   [qui sopra](#how-to-apply)).
3. Confronta il risultato con la tabella. Se hai usato `xdelta3`, dai al file nuovo il nome della traccia 1 originale. Il `.cue` e la traccia 2
   restano come sono.
4. Apri il `.cue`.

Con Delta Patcher 3.1.6 su Mac l'ho provata e il risultato è giusto. Con `xdelta3` da terminale non ancora: se i
codici coincidono, è andata bene.

### Cosa fa

- Sottotitoli per le battute parlate, che in origine non hanno alcun testo: 574 voci.
- Tradotti i messaggi che compaiono esplorando, il diario, il rapporto e il giornale.
- Tradotti anche inventario, spiegazione dei comandi, titoli dei capitoli, titoli di coda e schermata finale.
- C'è anche la versione TV dei capitoli 1 e 2.
- **Lingua** e **Movimento** (Classico o Moderno) sono righe nuove del menu Option e si salvano con le altre opzioni.
- Le voci restano in giapponese e il disco resta grande uguale.

Il gioco parte in inglese. Con i comandi moderni premi la croce verso il punto dello schermo in cui vuoi
andare: tutti i dettagli sono in [`patch/LEGGIMI.txt`](patch/LEGGIMI.txt).

### Non tradotto

- Il logo e i copyright originali del titolo, e i menu, che sono già in inglese.
- I versi della sigla impressi nel filmato TV.
- Scritte e manifesti dello scenario.

### Versioni

- **v1.1 beta** (29 dicembre 2026): la firma della traduzione è sulla schermata del titolo, sotto i copyright
  originali. Il resto del gioco è uguale. Se hai la v1.0, applica questa patch al disco giapponese originale,
  non a quello già tradotto.
- **v1.0 beta** (29 dicembre 2026): prima versione pubblica.

### Limiti noti

- Le voci sono state trascritte dall'audio: qualche battuta gridata può essere imprecisa.
- La lettura di 32 dei 67 nomi dello staff è solo probabile. L'elenco è nel LEGGIMI.
- Lingua e comandi si cambiano solo dal menu iniziale, non durante la partita.
- Coi comandi moderni ho provato i movimenti in 28 stanze del capitolo 1 e 53 del capitolo 2, e i combattimenti
  contro i demoni comuni. Nessun boss è ancora stato battuto con questa patch: il mio giocatore automatico ha
  perso con entrambi i comandi.

Lavoro amatoriale, gratuito e non ufficiale. Non venderlo e non condividere dischi già patchati: condividi solo
questa patch. Devilman appartiene a Go Nagai e Dynamic Planning, il gioco a Bandai.
