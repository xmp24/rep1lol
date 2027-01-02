# reparte todas las frases en hojas de 16; F="fracciones"
node -e '
const o=JSON.parse(require("fs").readFileSync("orden.json"));const F=(process.env.FR||".3 .8").split(" ");let a=o.flatMap(i=>F.map(f=>`i:${i}@${f}`));const q=[];for(let i=0;i<a.length;i+=16)q.push(a.slice(i,i+16));
q.forEach((g,k)=>{if(k%+process.env.N==+process.env.I)console.log(String(k).padStart(2,"0")+" "+g.join(" "))})' > lista_$I.txt
while read k g; do echo "node hoja.mjs salida/h$k.jpg 500 4 $g"; done < lista_$I.txt | xargs -P 3 -I{} bash -c "{}"
