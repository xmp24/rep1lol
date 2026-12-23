set -eo pipefail
export RAPIDO=1 SPP=${SPP:-5}
subir() { (cd $1 && rm -rf .git && git init -q -b out && git add -A && git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm seg && for t in 1 2 3 4 5 6 7 8; do git push -qf "$URL" out:refs/heads/$2 && exit 0; sleep $((t*6+RANDOM%10)); done; exit 1); }
cifra() { mkdir -p out/$ID; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out out/$ID/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in $1 -out seg.bin; split -b 90m seg.bin out/$ID/seg.; rm k.txt seg.bin; subir out s4-$TAG-$ID; }
bl() { pip install -q bpy==4.5.18 "numpy<2" "opencv-python-headless<4.12"; sudo apt-get -qq update && sudo apt-get -qq install -y --no-install-recommends ffmpeg libxrender1 libxxf86vm1 libxfixes3 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 >/dev/null; }
case $KIND in
asr) pip install -q faster-whisper; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir f; python scripts/asr4.py $ARGS; tar cf s.tar f; cifra s.tar;;
test) bl; mkdir f; for s in $SHOTS; do for q in 8 5 4; do echo "spp $q"; RAPIDO=$([ $q = 8 ] || echo 1) python scripts/render4.py --test $s $ARGS --spp $q --out f/$q 2>&1; done | cat | grep -E "BUILD|FRAME|rror|File |spp" | tee -a f/log.txt || true; done; tar cf s.tar f; cifra s.tar;;
render) bl; for s in $SHOTS; do rm -rf fr raw; mkdir -p fr raw; P=${s#*:}; q=${s%%:*}; [ "$P" = "$s" ] && P=0/1
  for try in 1 2 3; do python scripts/render4.py --shot $q --part $P --out fr 2>&1 | grep -E "BUILD|FRAME|rror|File " | tee -a raw/log.txt || true; python scripts/render4.py --check $q --part $P --out fr && break; done
  python scripts/render4.py --check $q --part $P --out fr; n=${q}_${P%/*}; R=$(python scripts/render4.py --rate $q)
  ffmpeg -v error -framerate $R -pattern_type glob -i "fr/*.png" -c:v libx264 -preset medium -crf 13 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv raw/$n.mp4; subir raw s4raw-$n; done;;
seg) pip install -q "numpy<2.3" opencv-python-headless pillow; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir -p cl; set -- $ARGS; python scripts/final4.py $1 x $2; subir sg s4seg-$1-${2%/*};;
final) pip install -q "numpy<2.3" opencv-python-headless pillow scipy soundfile pyloudnorm; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir -p f cl; python scripts/final4.py $ARGS 2>&1 | tee f/log.txt; [ -s f/OK ]; tar cf s.tar f; cifra s.tar;;
esac
