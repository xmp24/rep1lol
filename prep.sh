pip install -q cairocffi scipy >/dev/null 2>&1; sudo apt-get install -y -qq libcairo2 >/dev/null 2>&1
mkdir -p tex; R=$(git config --get remote.origin.url)
for k in dia noc alt alp roc; do git fetch -q --depth 1 origin refs/heads/glob-t4-$k && git archive FETCH_HEAD | tar x -C tex; done; cp nubes.jpg tex/; ls -la tex
gcc -O3 -march=x86-64-v3 -ffast-math -fopenmp -shared -fPIC -o globo.so globo.c -lm
