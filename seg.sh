# hojas: una captura por segundo, 24 por hoja
D=$(node -p 'Math.floor(JSON.parse(require("fs").readFileSync("linea.json")).dur)')
P=24; H=$(((D+P-1)/P)); for h in $(seq 0 $((H-1))); do [ $((h%N)) = $I ] && echo $h; done | xargs -P 3 -I{} bash -c 'h={}; a=$((h*24)); b=$((a+24)); [ $b -gt '$D' ] && b='$D'; node hoja.mjs salida/s$(printf %02d $h).jpg 480 4 r:$a.5-$b.3:1'
