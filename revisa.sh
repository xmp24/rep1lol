# hojas de revision: $1 paso (s), ANCHO por cuadro 410, 6 columnas, 36 por hoja
export ESTRICTO=1 ANCHO=${AN:-410} COLS=6
node -e "
const D=JSON.parse(require('fs').readFileSync('linea.json')).dur,p=$1,T=[];for(let t=p/2;t<D;t+=p)T.push(t.toFixed(2));const k=36,n=Math.ceil(T.length/k);for(let i=0;i<n;i++)if(i%$N==$I)console.log(String(i).padStart(2,'0')+' '+T.slice(i*k,i*k+k).map(t=>'t:'+t).join(' '))" > l.txt
cat l.txt | xargs -P 3 -L 1 sh -c 'n=$0; node hoja.mjs salida/r$n.jpg "$@"'
