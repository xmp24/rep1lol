cd /home/claude/sol_render; npx remotion bundle src/index-hw.ts --out-dir=/dev/shm/build 2>&1 | grep -iE "error|fail" ; 
