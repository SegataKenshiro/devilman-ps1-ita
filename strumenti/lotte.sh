#!/bin/zsh
# lotte.sh <sigla> : demoni comuni del cap. 2, moderno e classico in coppia
cd ${0:A:h}
for q in "4 8010d7b0" "6 8010d7b0" "27 8010d7b0" "46 8010d7b0" "33 8010d7b0,8010d440" "47 8010d7b0,8010d440" "40 8010d7b0,8010d440"; do set -- $1 ${=q}; f=$(printf %03d $2)
python3 lottatore.py $1$2m prove/vivo-ita-1/$f.mca $3 1 ${SECO:-7} 2>&1 | tail -1 & python3 lottatore.py $1$2c prove/vivo-ita-1/$f.mca $3 0 ${SECO:-7} 2>&1 | tail -1 & wait; done
