#!/bin/zsh
# foglio.sh <nome> <nome> : unisce i fogli di due prove (prime 4 righe) in foto/x.png
cd ${0:A:h}/../lavoro; rm -f foto/x.png
ffmpeg -v error -y -i prove/$1.png -i prove/$2.png -filter_complex "[0]crop=1920:720:0:0[a];[1]crop=1920:720:0:0[b];[a][b]vstack" foto/x.png
