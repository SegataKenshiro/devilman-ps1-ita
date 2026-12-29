DEVILMAN (PlayStation, Bandai, 2000) - ENGLISH + ITALIAN, v1.1 BETA
=================================================================
Language and controls (classic or modern) of your choice, on a single disc
(C)2026 Segata Kenshiro English/Italian Translation

New in v1.1: the translation credit under the copyrights on the title screen. The rest of the game is the same as v1.0 beta.
If you already have v1.0, apply this patch to the original Japanese disc, not to the translated one.

What it is
----------
A patch that translates Devilman for PlayStation (SLPS-02275) into English and Italian, directly from the Japanese:
- subtitles for all spoken lines, which have no text at all in the original: 574 voice clips across the three chapters,
  plus the TV version of chapters 1 and 2 (including its different ending for chapter 2);
- the 94 messages shown while exploring, Professor Asuka's diary and report, the newspaper headlines;
- the inventory, the controller descriptions, chapter titles, opening warning, staff roll and final screen.
The voices remain in Japanese. The patch does NOT contain the game: you need a copy of your own disc.

Language and controls are chosen in the menu
--------------------------------------------
The game starts in English with the classic controls. The Option menu has two new rows:
- Language: English or Italiano. It changes at once, no restart needed.
- Movement: Classic or Modern.
Move to the row and press left, right or Circle. Both choices are saved to the memory card with the other options and come back
when you load the game.
They can be changed only from the main menu, not during play. If you switch the console off and do not load a save, the game
starts in English again. The game menus stay in English, as in the original.

What changes in modern mode
---------------------------
Akira (chapter 1)
- The d-pad also works while crouching (Triangle), sneaking (Circle) and hanging (X).
- Crates: the direction you are pushing moves the crate; sideways or back lets go of it.
- Dodges: hold R2 and the controls go back to classic, double taps included.
Devilman, and Akira in chapters 2 and 3
- Dash: tap the same direction twice. You always move forwards: no side steps or back steps.
- L2 or R2 with a direction: you turn that way (psychic wave).
- Square or X while moving: advancing attack, whichever way you are going.
- Same as in the manual: Down + Circle (charged attack) and Triangle + Circle + Down. Press the buttons together.
- If you hold a direction while the camera angle changes, you keep going straight until you change direction.

What you need
-------------
A two-track BIN/CUE image of the disc. The patch applies ONLY to track 1:
  Devil Man (Japan) (Track 1).bin
  size    184,702,560 bytes
  MD5     cfae8a0bad1d83189373bd7740002079
  SHA-1   1b3f0219a9f564dcbdbca618a79fea5806fc5e7c
  CRC32   2ef1c374
Start from the original JAPANESE disc, never from an already modified one.

How to apply
------------
1. Make a copy of the game folder and keep the original safe.
2. With Delta Patcher (Windows, macOS, Linux) choose track 1, choose the .xdelta file and apply the patch. Use the COPY:
   Delta Patcher (3.1.6 on Mac) does not create a new file, it changes the one you choose. Or, from a terminal:
     xdelta3 -d -s "Devil Man (Japan) (Track 1).bin" "patch name.xdelta" "patched track 1.bin"
3. If you used xdelta3, give the resulting file the same name as the original track 1 and put it in its place in the COPY: the .cue file and
   track 2 (audio) stay as they are.
4. Start the game from the .cue file.

Expected result (track 1)
-------------------------
  size    184,702,560 bytes (unchanged: it fits on a normal CD)
  MD5    6b177f21ddc953e11a2f20bf20bf0535
  SHA-1  b33e277d2aa583d9b49241a859609660fa284b6e
  CRC32  0b484c97
If the checksums do not match, the source disc is not the right one.

What was tested (Mednafen 1.32.1 on a Mac, scripted input)
----------------------------------------------------------
On this all-in-one disc:
- Boot in English; Option menu with all the new rows, language switched ten times in a row, controller descriptions in Italian,
  leaving with X and with Circle.
- Beginning of the three chapters in Italian and English; TV version: chapter 1 in Italian, chapter 2 in English.
- Every inventory item and the TV version staff roll in both languages; final screen in Italian.
- After the ending, with Italian and modern controls, the game goes back to the title and both choices are kept.
- Memory card: save, restart and load in Italian/modern; an English/classic save loaded after choosing Italian.
- Modern controls, eight directions: correct in 28 rooms of chapter 1 (Italian and English) and in all 53 rooms of chapter 2
  reachable through doors (Italian), including the arenas of Zan, Jinmen and the final battle. Where there are enemies the test
  used a cheat to lock health; the character does not respond while being hit. The bosses were not beaten this way.
- Fights played by an automatic player (chapter 2, real health, starting psychic energy raised to the level that allows the
  transformation): against ordinary demons, out of 14 fights, 9 won and 1 lost with modern controls, 7 won and 1 lost with
  classic ones; the others were not over when time ran out. Against bosses it always lost, with both control types.
- Classic controls: same movements as the disc without the modern controls, step by step, in two situations (chapter 1 and chapter 2).
- 28 voice clips of the TV version were stored twice on the disc: they are now read from the identical copy, and the space freed
  holds the second language. Each one was triggered in the game: the data loaded is the original data.
- All files of both languages compared with those of the single-language working versions; CD error-correction codes (EDC/ECC) valid.
Tested only with the single-language working versions, which have the same texts and the same controls code: all rooms with examinable spots, final
battles, crates, ledges, doors and stairs, transformation.
Delta Patcher 3.1.6 on macOS: it applies the patch and gives the expected result.
NOT tested: a full playthrough, puzzles, the ending of chapter 1, the TV version endings, real hardware, a burned CD, other
emulators, xdelta3 from a terminal.
If the game freezes or graphics look broken, please report the exact spot, the language and the controls selected.

Known limitations
-----------------
- The voices have no text on the disc: they were transcribed from the audio with speech recognition and corrected from context.
  Some shouted lines may be inaccurate. Screams and wordless cries have no subtitle.
- Report, newspaper, end-of-chapter cards and messages tied to specific story moments were checked only in the rebuilt images
  in English. Subtitle timing was computed from the audio, not checked by ear in the game.
- Left as in the original: title logo and copyright, menus (already in English), the song lyrics burned into the TV movie, and signs and posters in the scenery.
- Names in the credits: the original characters are kept, with the reading next to them (below them in the TV version). The
  reading of a Japanese name cannot be derived with certainty from its characters: 35 out of 67 are confirmed by sources,
  these 32 are only probable. If you know a correct one, please report it:
    Yoshimitsu Watanabe 渡辺よしみつ; Daisuke Umino 海野大輔; Hirotoshi Baba 馬場博年;
    Masato Takahashi 高橋正人; Satoshi Kazuma 加津間聡; Masahiro Kamada 鎌田政宏;
    Hirotomo Sakamoto 坂元宏知; Masakazu Dohi 土肥正和; Takashi Watanabe 渡部貴司;
    Taira Sanuki 讃岐平; Naoaki Isshiki 一色直朗; Takami Kubo 久保貴美;
    Tetsuya Otsu 大津哲也; Masahiro Wada 和田雅弘; Kazuhisa Higuchi 樋口和久;
    Tsuyoshi Furihata 降旗剛; Hideyuki Kikuchi 菊地秀行; Toshihiro Uchibori 内堀利広;
    Hirokazu Tamai 玉井裕和; Minako Sahara 佐原美奈子; Hiroko Yamada 山田浩子;
    Koichi Akiyama 秋山晃一; Yoshiko Murai 村井佳子; Hiroki Abe 阿部裕軌;
    Akihisa Saotome 五月女晃久; Yasuyuki Takahashi 高橋康之; Mitsuru Hidaka 日高充;
    Takayuki Aihara 相原高幸; Takanori Arima 有馬孝哲; Takashi Hayashi 林隆司;
    Hideaki Tomioka 富岡英明; Koji Hoshikawa 干川耕司.
- Names: Silen (シレーヌ), Akira Fudo, Ryo Asuka, Miki Makimura, Jinmen, Kaim, Agwel, Gelmer.

Credits
-------
- Font: Cabin (Impallari Type, SIL Open Font License).
- Go Nagai, Dynamic Planning and Bandai: the work and the game, of which they remain the sole owners.

A free fan translation. Do not sell the patch and do not distribute pre-patched discs.
