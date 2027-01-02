sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1 || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1)
NF=36883; T=$((N*3))
for j in 0 1 2; do k=$((I+j*N)); a=$((NF*k/T)); b=$((NF*(k+1)/T)); n=$(printf %02d $k)
( for t in 1 2; do node render.mjs $a $b salida/q$n.mp4 salida/h$n.mp4 && break; done; echo "$n $a $b" ) & done; wait
ls -la salida | awk '{s+=$5} END{print "MB",s/1e6}'
