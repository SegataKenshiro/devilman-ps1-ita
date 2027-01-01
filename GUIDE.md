# How this translation was made, and how to use these tools

This guide is for anyone who wants to study, rebuild, correct or adapt the Devilman (PlayStation, 2000) translation.
You don't need an AI assistant to use anything here: everything is plain text files and Python scripts that you run
from a terminal.

- **Just want to play?** You don't need this repo. Get the patch from
  [devilman-ps1-multi-patch](https://github.com/SegataKenshiro/devilman-ps1-multi-patch).
- **Want to fix a line or try another language?** Read [Rebuild the disc](#1-rebuild-the-disc), then
  [Change the texts](#2-change-the-texts) and [Add another language](#3-add-another-language).
- **Want to know why things are the way they are?** Start from [How the work was done](#how-the-work-was-done).

The scripts, their comments and the work diary ([`PIANO.md`](PIANO.md)) are in Italian. There is a small
[glossary](#glossary) at the end.

---

# Using the tools on your own

## What you need

- **Your own copy of the Japanese disc**, as two `.bin` tracks. It is not included and never will be.
  Track 1 must be exactly this one:

  | | |
  |---|---|
  | Size | 184,702,560 bytes |
  | MD5 | `CFAE8A0BAD1D83189373BD7740002079` |
  | SHA-1 | `1B3F0219A9F564DCBDBCA618A79FEA5806FC5E7C` |

- **Python 3** with NumPy and Pillow: `python3 -m pip install numpy pillow`
- About 1.5 GB of free space.
- Only for the automatic tests: zsh, `ffmpeg`, GNU `timeout`, the [Mednafen](https://mednafen.github.io/) emulator and your own PlayStation
  BIOS. To play-test by hand, any PlayStation emulator you already use should do.

This was all done on a Mac, with Python 3.9, NumPy 2.0 and Pillow 11.3. **Linux and Windows have not been tried.** On Windows
use WSL: some scripts call `cp`. Use the same Pillow version if you want the exact same bytes, because Pillow draws the letters.

## 1. Rebuild the disc

Do this once before changing anything. If you get the published checksum, your setup works.

**Step 1. Get the repo and make the working folders.**

```bash
git clone https://github.com/SegataKenshiro/devilman-ps1-ita
cd devilman-ps1-ita
mkdir -p lavoro/originale lavoro/file lavoro/voci/wav lavoro/disco-prova lavoro/verifica
```

Everything about the game stays inside `lavoro` ("work"). **Never commit or share that folder.**

**Step 2. Copy your two tracks** into `lavoro/originale`, with these exact names:

```
Devil Man (Japan) (Track 1).bin
Devil Man (Japan) (Track 2).bin
```

Then put a second copy of Track 2 where the build script looks for it:

```bash
cp "lavoro/originale/Devil Man (Japan) (Track 2).bin" "lavoro/disco-prova/Devilman traccia 2.bin"
```

**Step 3. Create the file** `lavoro/disco-prova/Devilman prova.cue` with this content. The script uses it as a template:

```
FILE "Devilman prova.bin" BINARY
  TRACK 01 MODE2/2352
    INDEX 01 00:00:00
FILE "Devilman traccia 2.bin" BINARY
  TRACK 02 AUDIO
    INDEX 00 00:00:00
    INDEX 01 00:02:00
```

**Step 4. Extract the game files.**

```bash
python3 strumenti/disco.py estrai "lavoro/originale/Devil Man (Japan) (Track 1).bin" lavoro/file
```

**Step 5. Extract the voices.** They are needed because the subtitle timing is computed from the audio. This one must be run from
inside `lavoro`, and it can take several minutes:

```bash
cd lavoro
python3 ../strumenti/voci.py estrai voci/wav
cd ..
```

You should end up with 1180 `.wav` files.

**Step 6. Build.**

```bash
python3 strumenti/unica.py
```

The result is `lavoro/disco-unico/Devilman.cue`, ready for an emulator. It took from a few seconds to a couple of minutes here,
depending on the drive.

**Step 7. Check it.**

```bash
python3 strumenti/disco.py info lavoro/disco-unico/Devilman.bin
```

With the texts unchanged, the MD5 must be `6b177f21ddc953e11a2f20bf20bf0535`. These steps were tested on a fresh clone of this repo and
gave exactly the published disc and patch.

## 2. Change the texts

All the texts are in [`testo`](testo), as UTF-8 files. Each one exists as `-eng` and `-ita`. Edit, run `unica.py` again, play.
Lines starting with `#` are comments, except in the `lunghi` files. **Never change the codes at the start of a line**: they say where the
text goes in the game.

| File | What it holds | Format |
|---|---|---|
| `voci1`, `voci2`, `voci3` | Subtitles of chapters 1, 2 and 3 | `number text` |
| `voci5` | Different ending of the TV version of chapter 2 | `number text` |
| `messaggi` | Messages while exploring | `address\|line/line/line` |
| `lunghi` | Inventory, diary, report, newspaper, chapter titles, warning | `[section]` and then lines |
| `comandi` | Controller descriptions | `address\|line\|line` |
| `crediti` | Staff roll: roles and headings | `address\|text` |
| `nomi-titoli.txt` | Readings of the staff names, shared by both languages | `number\|width\|reading` |

**Subtitles.** The number is the voice clip, so clip 12 of chapter 1 is `lavoro/voci/wav/SSTAKR_012.wav` (`SSTDEV` is chapter 2,
`SSTSLN` chapter 3, `SSTDEVT` the TV version of chapter 2). Listen to it while you translate.

- `|` starts a new page; the script picks the nearest pause in the voice.
- `|6.6|` starts a new page at about 6.6 seconds.
- A page can have two lines at most. Line breaks are automatic.
- A missing number means a scream or a wordless cry: no subtitle.

```
11 Drawn by the strange words of my best friend Ryo, I set out for the Asuka mansion. |6.6| I had no idea that…
```

**Controller descriptions.** Words in `{braces}` are drawn in orange. `_q _x _t _o` are the Square, Cross, Triangle and Circle symbols.

**Menu rows.** "Language" and "Movement" are not in `testo`: they are in the line starting with `VOCI=` in
[`strumenti/unica.py`](strumenti/unica.py). The other menus are pictures that were already in English, and were left alone.

**Images.** Messages, inventory and titles are pictures in the game. You don't need to draw anything: the script erases the Japanese,
writes your text with the Cabin font and puts the picture back.

### Check for lines that are too long

`unica.py` does not print warnings about single subtitles. This does, and it is worth running every time:

```bash
python3 strumenti/testi.py eng
python3 strumenti/testi.py ita
```

It lists lines that don't fit on two rows (`non sta in due righe`: **that page would be missing in the game**) and pages that go by
too fast (`caratteri/s`, more than 21 characters per second). It covers `voci1`, `voci2` and
`voci3`, not `voci5`: keep those lines short and check them in the game.

### When the build stops with an error

Most scripts stop with an `AssertionError` instead of building a broken disc. The usual reasons:

| What you see | Meaning | What to do |
|---|---|---|
| `KeyError: 'ñ'` (or another letter) | That letter is not in the subtitle font | See [the font](#the-font) |
| `('ita', 33500)` or similar, in `dati_testi` | Subtitles over 32,768 bytes | Shorten some lines |
| Error in `blocco` | A picture, once compressed, no longer fits in its place | Shorten that text |
| Error in `adatta` | A line is too wide even with the smallest letters | Shorten it, or split it with `/` |
| Error in `messaggi` | Too many lines for that picture | Use fewer `/` |
| `settore non vuoto` | The starting disc is not the original | Use a clean Japanese disc |

## 3. Add another language

The disc holds **two** languages, and there is no room prepared for a third. The simplest way is to **replace Italian** and keep
English:

1. Copy each `-eng.txt` file over its `-ita.txt`, so you start from a complete text, and translate it. The ones that count are `voci1`,
   `voci2`, `voci3`, `voci5`, `messaggi`, `lunghi`, `comandi` and `crediti`. Keep the `ita` in the file names: the scripts look for it.
2. Change the Italian entries in the `VOCI=` line of `strumenti/unica.py`: for example `Movimiento`, `Clásico`, `Moderno`, `Idioma`, `Español`.
3. Add your letters to the font (below).
4. Build, run the length check, and play.

This route was tried with a few Spanish lines: the disc builds, the menu shows "Idioma: Español", and a subtitle with `¿ ¡ í ñ` appears correctly in
the game. A complete third language has never been made.

Two limits matter more than the others:

- **Space for subtitles: 32,768 bytes per language.** English uses 31,900 and Italian 32,069, so they are almost full. If your
  language tends to run longer, plan for short lines from the start.
- **The font**, which is almost full too.

### The font

The subtitle letters are listed in `LETTERE` in [`strumenti/sottotitoli.py`](strumenti/sottotitoli.py) and drawn into a picture of 256×64
dots. To change language, replace the Italian accented letters with yours. These sets were measured with the script, with English always included:

| Letters in place of the Italian ones | Size 14 (current) | Size 13 |
|---|---|---|
| Spanish, basic: `ñ¿¡áéíóúü` | fits | fits |
| Spanish, with capitals: `ñÑ¿¡áéíóúÁÉÍÓÚüÜ` | does not fit | fits |
| French: `àâçèéêëîïôùûœÀÇÈÉÊ` | does not fit | fits |
| Portuguese: `ãõâêôáéíóúàçÁÉÃÇ` | does not fit | fits |
| German: `ÄÖÜäöüß` | fits | – |

The size is `CORPO` in the same file, and it changes English too. Alphabets that are not Latin would need a different font, and nobody has tried.

Pictures don't have this limit: they can use any letter that the Cabin font contains.

## 4. Make your patch

```bash
python3 strumenti/unica_patch.py
```

It writes the `.xdelta` into `patch-unica`, applies it to the original, checks that the result is identical to your disc and writes the
readme files with the new checksums. **Before you run it for your own version**, change the patch name inside `unica_patch.py` and the texts in
`testo/leggimi-unica-eng.txt` and `-ita.txt`: they describe this translation, its credits and its tests, not yours. The credit on the title screen is in
`firma()` in `strumenti/grafica.py`.

Share only the patch, never the disc.

## 5. Test without playing by hand (optional)

`strumenti/gira.sh` runs Mednafen hidden and muted, presses buttons at the frames you choose, and saves a sheet of screenshots plus a save state
you can restart from.

Put your BIOS in `lavoro/mednafen/firmware` and a Mednafen configuration in `lavoro/mednafen/mednafen.cfg`. Then, from `strumenti`:

```bash
zsh gira.sh "$PWD/../lavoro/disco-unico/Devilman.cue" 6 title 1 "300-640 START/60"
```

That means: run for 6 seconds, call the test `title`, take one picture per second, tap START between frames 300 and 640. The pictures end up in
`lavoro/prove/title.png`. Buttons: `START SEL X O Q T L1 R1 L2 R2 SU GIU SX DX` (Q Square, T Triangle; up, down, left, right).

The other `giro*.py`, `stato*.py`, `prova*.py`, `vivo_*.py` and `lott*` scripts are test benches written for one job. Many expect save states that
are not in the repo, and a few contain paths from my computer. Read them as examples, not as ready-made tools.

---

# How the work was done

## Who did what

Segata Kenshiro started the project in December 2026, chose the direction, the names and the features, tried the builds and decided what to publish.
The technical work was done with an AI assistant, Claude: reading the game's code, writing the tools, transcribing and translating the
voices, running the tests. The sources and the doubts are written down, so that anyone can check them.

## 1. Understanding the disc

There was no readable text to replace. The messages are compressed pictures, and the story is told **only by voices**, with
nothing on screen. So the job was split in two: redraw the pictures, and add a subtitle system the game never had.

- `disco.py` reads the disc, `lz.py` opens and closes the game's compression, `tim.py` reads the pictures.
- The maps of what was found are in [`note`](note).

## 2. Transcribing and translating

- The voices were extracted (`voci.py`) and transcribed on the computer, offline, with the Whisper large-v3 speech recognition model (`trascrivi.py`),
  giving it the characters' names as a hint. Doubtful lines were transcribed again with cleaner audio (`riascolta.py`).
- The transcriptions were corrected from context and translated. **Both languages come from the Japanese**: the English is not a
  translation of the Italian.
- Subtitles whose clip is a scream with no words were left out on purpose.

It is still speech recognition: some shouted lines may be wrong. If you know Japanese, corrections are very welcome.

## 3. Showing the subtitles

A small program was added to the game (`sottotitoli.py`, assembled by `mipsasm.py`). It notices when a voice starts, looks up its
number, and draws the text over the scene.

- Code and texts are loaded into memory **once at start-up**, from empty sectors at the end of Track 1, and again only when you change language.
  Nothing extra is read from the disc while you play. That was a requirement, because the patch must also make sense on a real CD.
- Page changes follow the pauses in the voice (`testi.py`).

## 4. Modern controls

The original uses tank controls: up walks forward, left and right turn. The modern ones (`moderni.py`) compare the direction you press with the
camera, turn the character that way and then tell the game you pressed "up". The game keeps doing its own walking, so collisions and doors stay
the original ones.

When the camera changes while you hold a direction, the character keeps going straight until you change direction. Without this, it would turn back at every cut.

## 5. One disc with two languages

At first there were two patches, plus a separate one for the controls. They were then joined, because one patch with everything in the Option menu is simpler for the player.

The space for the second language came from the game itself: 28 voice clips of the TV version were stored twice on the disc, byte for byte. The game now
reads the other copy, and the freed space (1,043 sectors, 876 used) holds Italian. `unica.py` does all this.

## The choices, and why

| Choice | Reason |
|---|---|
| Voices stay in Japanese, with subtitles | They are the original performance, and there is no dub to use |
| English at start-up, Italian from the menu | More people can use the same patch |
| Modern controls are an option | The original controls are part of the game, and must stay available |
| The disc keeps its size and its error-correction codes are redone | It has to fit on a normal CD |
| Staff names keep their kanji, with the reading next to them | A reading can't be known for certain from the characters |
| 32 of 67 readings are marked as only probable | Better to say so than to make them look certain. Sources are in [`testo/nomi-staff.md`](testo/nomi-staff.md) |
| "Silen" for シレーヌ | Project choice |
| Logo and menus untouched | The menus were already in English; the logo is the original one |
| The patch never contains the game | It holds only the changes, and needs your own disc |

## How it was tested

Mostly by machine, in Mednafen: scripts walked through the rooms, examined objects, tried eight directions in each room, changed language,
saved and loaded. The full list, with what was seen in which language, is in [`testo/prove-unica-eng.txt`](testo/prove-unica-eng.txt).

**Not tested:** a complete playthrough, the bosses (the automatic player always lost), the puzzles, the ending of chapter 1, a real console, a burned CD. Subtitle timing was
computed, not checked by ear.

## What is not translated

The title logo and the original copyright line, the song lyrics inside the TV movie, and signs and posters in the scenery.

---

# Reference

## What is in the repo

| Folder | Content |
|---|---|
| `testo` | All the texts, in both languages |
| `strumenti` | The scripts. Each one starts with a line saying what it does |
| `strumenti/font` | The Cabin font and its licence |
| `note` | Maps of the game's files |
| `patch-unica` | The published patch and its readme files |
| `github`, `romhacking` | Texts and screenshots used for publishing |
| `PIANO.md` | The work diary, with the addresses found in the game |

## The scripts that matter

| Script | Job |
|---|---|
| `disco.py` | Reads and extracts the disc |
| `voci.py` | Extracts the voices |
| `testi.py` | Reads the subtitles and computes their timing; also the length check |
| `grafica.py`, `scritte.py` | Redraw the pictures with text |
| `sottotitoli.py` | The subtitle program and the font |
| `moderni.py` | The modern controls |
| `unica.py` | Builds the final disc |
| `unica_patch.py`, `crea_patch.py`, `vcdiff.py` | Make the patch and check it |
| `scrivi.py`, `settore.py` | Write the sectors and redo their error-correction codes |

`costruisci.py`, `rifai_patch.py` and `patch_comandi.py` belong to the older, separate patches.

## Where things are in memory

For programmers. Addresses are in the PlayStation's memory unless stated otherwise; the rest is in `PIANO.md` and in the comments of `unica.py`.

| Address | Use |
|---|---|
| `0x8000BF80` | Subtitle font, 8 KB |
| `0x801F3000`–`0x801F4800` | Added code |
| `0x801F4800`–`0x801FC800` | Subtitles of the current language, 32 KB |
| `0x801FC800`–`0x801FE800` | Drawing commands |
| `0x80012CD8` | Loader, 456 of 460 bytes used |
| Disc sector 78380 onwards | Font, code and English subtitles |
| Disc sectors 64470–65512 | Second language, in place of the duplicate voices |

The added code is almost full as well: 6,088 of 6,144 bytes.

## Glossary

| Italian | English |
|---|---|
| strumenti | tools |
| testo, voci, messaggi | text, voices, messages |
| comandi, crediti, lunghi | controls, credits, long texts |
| lavoro | work |
| disco, traccia, settore | disc, track, sector |
| costruisci, estrai, scrivi | build, extract, write |
| prova, prove | test, tests |
| stato | save state |
| firma | signature (the credit on the title screen) |

## Rules for reusing this

- Devilman belongs to Go Nagai and Dynamic Planning, the game to Bandai. This is a free, unofficial fan work.
- Never publish the disc, its files or its voices. Never sell the patch.
- The Cabin font has its own licence, the SIL Open Font License: [`strumenti/font/OFL.txt`](strumenti/font/OFL.txt).
- If you build something on this work, please credit Segata Kenshiro and link this repo.
- Found a mistake? Open an [issue](https://github.com/SegataKenshiro/devilman-ps1-multi-patch/issues) and say the exact spot, the language and the controls you were using.
