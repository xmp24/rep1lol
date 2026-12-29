# baja.sh prefijo n [repo] : trozos que falten
for i in $(seq 0 $(($2-1))); do [ -s tz/$i.mp4 ] || bash trae.sh $1$i tz/$i.mp4 $3 >/dev/null 2>&1; done; ls tz | wc -l
