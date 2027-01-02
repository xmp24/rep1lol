# mux.sh CARPETA_VIDEOS DESTINO : monta mp4 con su audio, version sin musica y .m4a de doblajes
V=$1; O=$2; A=/dev/shm/shm/au; mkdir -p $O/242_shorts_mundial/{mapa_curioso,atlas_of_war} $O/243_serie_suscriptores
enc(){ ffmpeg -v error -y -i "$1" -c:a aac -b:a 256k "$2"; }
pon(){ v=$1;l=$2;d=$3;shift 3; for s in "" _sinmusica;do ffmpeg -v error -y -i $V/$v.mp4 -i $A/${v}_$l$s.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $d$s.mp4; done; for k in "$@";do enc $A/${v}_$k.wav ${d}_doblaje_$k.m4a; done; }
M=$O/242_shorts_mundial
pon m1 es $M/mapa_curioso/mundial_1_mexico_guatemala; pon m2 es $M/mapa_curioso/mundial_2_argentina_uruguay; pon m3 es $M/mapa_curioso/mundial_3_colombia_venezuela; pon m4 es $M/mapa_curioso/mundial_4_peru_chile
pon a1 en $M/atlas_of_war/worldcup_1_india_bangladesh hi bn; pon a2 en $M/atlas_of_war/worldcup_2_usa_mexico es; pon a3 en $M/atlas_of_war/worldcup_3_indonesia_philippines id tl; pon a4 en $M/atlas_of_war/worldcup_4_brazil_france pt fr
D=$(python3 -c "import json;print(json.load(open('/home/claude/shm/lineas/serie.json'))['dia'])"); pon serie es $O/243_serie_suscriptores/guerra_suscriptores_dia$D
