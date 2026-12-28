#!/bin/zsh
# unica_prove.sh <nome> <ita|eng> <3 cap.1 | 9 cap.2 | f cap.3 | 12 TV1 | 18 TV2> <secondi> [altri tasti] : dal menu alla partita, col disco unico
cd ${0:A:h}; D="$PWD/../lavoro/disco-unico/Devilman.cue"; S="300-2360 START/60"
if [ $2 = ita ]; then S="$S; 2700-2706 GIU; 2760-2766 GIU; 2820-2826 O; 3060-3066 SU; 3120-3126 SU; 3180-3186 DX; 3300-3306 SU; 3360-3366 DX; 3420-3426 GIU; 3480-3486 GIU; 3540-3546 O; 3780-3786 SU; 3840-3846 SU; 3900-3906 O"
else S="$S; 2700-2706 O"; fi
[ $3 = 3 ] || export EXTRA="8001a710=240200$(printf %02x 0x$3)${EXTRA:+,$EXTRA}"
SALTA=${SALTA:-66} FOGLIO=${FOGLIO:-8x7} zsh gira2.sh "$D" $4 $1 ${FPS:-0.6} "$S${5:+; $5}"
