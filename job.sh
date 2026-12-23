set -eo pipefail
export RAPIDO=1 SPP=${SPP:-5}
subir() { (cd $1 && rm -rf .git && git init -q -b out && git config http.postBuffer 1048576000 && git config http.version HTTP/1.1 && git add -A && git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm seg && for t in 1 2 3 4 5 6 7 8; do git push -qf "$URL" out:refs/heads/$2 && exit 0; sleep $((t*6+RANDOM%10)); done; exit 1); }
cifra() { mkdir -p out/$ID; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out out/$ID/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in $1 -out seg.bin; split -b 90m seg.bin out/$ID/seg.; rm k.txt seg.bin; subir out wc-$TAG-$ID; }
bl() { pip install -q bpy==4.5.18 "numpy<2" "opencv-python-headless<4.12"; sudo apt-get -qq update && sudo apt-get -qq install -y --no-install-recommends ffmpeg libxrender1 libxxf86vm1 libxfixes3 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 >/dev/null; }
PJ=worldc; MX=mix6b
aud() { for b in ocaud ocvoz-$PJ; do rm -rf q; git init -q q; git -C q fetch -q --depth 1 "$URL" refs/heads/$b; git -C q checkout -q FETCH_HEAD; rm -rf q/.git; cp -r q/* .; rm -rf q; done; ls mus voz | head -60; }
case $KIND in
asr) pip install -q faster-whisper; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir f; python scripts/asr4.py $ARGS; tar cf s.tar f; cifra s.tar;;
asr6) pip install -q faster-whisper; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir f; python scripts/asr6.py $ARGS | tee f/log.txt; tar cf s.tar f; cifra s.tar;;
mix) pip install -q faster-whisper 'numpy<2.3' scipy soundfile pyloudnorm; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir -p f out; aud; set -- $ARGS; N=$1; shift; for l in $*; do python scripts/saca2.py $MX $l f/${N}_$l.m4a | tee -a f/log.txt; python scripts/asrmix.py f/${N}_$l.m4a $l f/asr_$l.json | tee -a f/log.txt; done; tar cf s.tar f; cifra s.tar;;
align) pip install -q torch --index-url https://download.pytorch.org/whl/cpu; pip install -q sentence-transformers 'numpy<2.3'; mkdir f; python scripts/align6.py; tar cf s.tar f; cifra s.tar;;
test) bl; mkdir -p f; for s in $SHOTS; do RAPIDO=1 timeout 900 python scripts/render4.py --test $s --n 3 --w 640 --spp 5 --out f 2>&1 | grep -E "BUILD|FRAME|rror|File |line" | tee -a f/log.txt || true; done; python scripts/hoja5.py f f/hoja_$ID.jpg 3 || true; rm -f f/*.png; tar cf s.tar f; cifra s.tar;;
render) bl; for s in $SHOTS; do rm -rf fr raw; mkdir -p fr raw; P=${s#*:}; q=${s%%:*}; [ "$P" = "$s" ] && P=0/1
  for try in 1 2 3; do python scripts/render4.py --shot $q --part $P --out fr 2>&1 | grep -E "BUILD|FRAME|rror|File " | tee -a raw/log.txt || true; python scripts/render4.py --check $q --part $P --out fr && break; done
  python scripts/render4.py --check $q --part $P --out fr; n=${q}_${P%/*}; R=$(python scripts/render4.py --rate $q)
  ffmpeg -v error -framerate $R -pattern_type glob -i "fr/*.png" -c:v libx264 -preset medium -crf 13 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv raw/$n.mp4; subir raw wdraw-$n; done;;
seg) pip install -q "numpy<2.3" opencv-python-headless pillow; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir -p cl; set -- $ARGS; python scripts/final6.py $1 x $2; subir sg wcseg-$1-${2%/*};;
vista) pip install -q "numpy<2.3" opencv-python-headless pillow scipy soundfile pyloudnorm; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir -p f out; aud; python scripts/vista.py $ARGS | tee f/log.txt; tar cf s.tar f; cifra s.tar;;
final) pip install -q "numpy<2.3" opencv-python-headless pillow scipy soundfile pyloudnorm; sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg >/dev/null; mkdir -p f cl out; aud; python scripts/final6.py $ARGS 2>&1 | tee f/log.txt; [ -s f/OK ]; pip install -q faster-whisper; VL=en; [ $PJ = indol ] && VL=id; python scripts/asrmix.py f/$(set -- $ARGS; echo $2).mp4 $VL f/asr_$VL.json | tee -a f/log.txt; tar cf s.tar f; cifra s.tar;;
esac
