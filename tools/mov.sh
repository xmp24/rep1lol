#!/bin/bash
cd /home/claude/p120/sp; for n in "$@"; do rm -rf tmp/mv$n; mkdir -p tmp/mv$n/shorts; cp -r public/shorts/s$n tmp/mv$n/shorts/; cp public/shorts/fondo_mundo.jpg tmp/mv$n/shorts/
nice -n 10 npx remotion render src/shorts/index.ts Short$n /home/claude/p120/out/mov$n.mp4 --public-dir=tmp/mv$n --muted --scale=0.3 --crf=22 --concurrency=1 --log=error > out/mov$n.log 2>&1; rm -rf tmp/mv$n; echo fin $n; done
