# baja_tex.sh DIR : trae las texturas de las ramas glob-b-*
mkdir -p $1; T=$(mktemp -d /dev/shm/btXXXX); git -C $T init -q; U=${2:-https://github.com/xmp24/rep1lol}
for k in W E alt eur roc jap nze isl alA alB alC; do [ -f $1/.$k ] && continue; for i in 1 2 3 4 5; do git -C $T fetch -q --depth 1 $U refs/heads/glob-b-$k 2>/dev/null && { git -C $T archive FETCH_HEAD | tar x -C $1; cp $1/log.txt $1/log_$k.txt; touch $1/.$k; break; }; sleep 5; done; done; rm -rf $T; rm -f $1/log.txt
