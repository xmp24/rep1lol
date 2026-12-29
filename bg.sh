#!/bin/bash
# bg.sh trae|lleva NOMBRE : fondos ya hechos de este trozo
U="https://x-access-token:$TK@github.com/$RP"; B=mu3bg-$2
if [ $1 = trae ]; then git clone -q --depth 1 -b $B $U bg 2>/dev/null && rm -rf bg/.git && echo "FONDOS $(ls bg | wc -l)"; true
else cd bg && git init -q -b b && git add -A && git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm b && for t in 1 2 3; do git push -q -f $U b:refs/heads/$B 2>/dev/null && break; sleep 5; done; true; fi
