# hojas de todos los planos: $I de $N ; HOJA=20 por imagen
node -e "import('./escena.mjs').then(m=>console.log(m.PL.length))" > n.txt; P=$(cat n.txt); S=${S:-20}; h=0; for a in $(seq 0 $S $((P-1)));do if [ $((h % N)) = $I ];then COLS=5 ANCHO=${ANCHO:-440} node hoja.mjs salida/t$(printf %02d $h).jpg planos:$a-$((a+S-1))@${F:-.6};fi;h=$((h+1));done
