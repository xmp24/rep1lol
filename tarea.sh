npx remotion browser ensure >/dev/null; node herramientas/fotosL.mjs salida/f L:$(cat lg/fotos.txt); cd salida; for i in 0 1; do ls f/*.jpeg | sort | awk -v i=$i "NR>28*i && NR<=28*(i+1)" > l$i; ffmpeg -v error -y $(sed "s/^/-i /" l$i) -filter_complex "$(python3 -c "
n=sum(1 for _ in open(\"l$i\"));c=4
print(\"\".join(f\"[{k}:v]\" for k in range(n))+f\"xstack=inputs={n}:layout=\"+\"|\".join((\"+\".join([\"w0\"]*(k%c)) or \"0\")+\"_\"+(\"+\".join([\"h0\"]*(k//c)) or \"0\") for k in range(n))+\":fill=black\")")" -q:v 3 hoja$i.jpg; done; rm -rf f
