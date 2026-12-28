#!/bin/zsh
# gira.sh <cue> <secondi reali> <nome> <fps foto> "<copione>" [stato di partenza .mca]
# Mednafen nascosto e muto. Fa prove/<nome>.png (foglio) e prove/<nome>.mca (stato finale, da cui si puo' ripartire).
cd ${0:A:h}/../lavoro; mkdir -p prove
H=$PWD/mednafen-prove/$3; mkdir -p $H/{mcs,cheats,firmware}; cp -n mednafen/firmware/* $H/firmware/ 2>/dev/null; cp mednafen/*.cfg $H/ 2>/dev/null   # casa separata: prove in parallelo
export MEDNAFEN_HOME=$H CASA=$H SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
MD=deadb9e45909ced03cb3df55692d8826; S="$H/mcs/${1:t:r}.$MD.mca"
V=${TMPDIR:-/tmp}/devilman-$3.mov; rm -f $V $H/mcs/*.mca(N); [ -n "$6" ] && cp "$6" "$S"
python3 ../strumenti/pilota.py $MD "$5"
timeout -s INT $2 mednafen -sound 0 -autosave 1 -nothrottle 1 -qtrecord $V -qtrecord.vcodec cscd "$1" </dev/null >prove/$3.log 2>&1
cp "$S" prove/$3.mca; grep -iE "cheats? loaded|sorry|corrupt" prove/$3.log
ffmpeg -v error -y -ss ${SALTA:-0} -i $V -vf "fps=${4:-0.25},scale=240:180,tile=${FOGLIO:-8x6}" -frames:v 1 prove/$3.png
ffmpeg -i $V 2>&1 | grep -o "Duration: [0-9:.]*"; [ -n "$TIENI" ] && cp $V prove/$3.mov; rm -f $V   # filmato sul disco interno: quello esterno rallenta
