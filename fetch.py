import sys,subprocess,os
def get(i,out):
    d='/home/claude/ghf'; os.makedirs(d,exist_ok=True); r=lambda c:subprocess.check_output(c,shell=True)
    if not os.path.exists(d+'/.git'): r(f'git init -q {d}; git -C {d} remote add origin https://github.com/xmp24/rep1lol')
    r(f'git -C {d} fetch -q --depth 1 origin uscan-o-{i}'); h=r(f'git -C {d} rev-parse FETCH_HEAD').decode().strip()
    n=sorted(x for x in r(f'git -C {d} ls-tree --name-only {h}').decode().split() if x.startswith('c.enc'))
    r(f'git -C {d} show {h}:k.enc | openssl pkeyutl -decrypt -inkey ~/.atlas/uscan_priv.pem -out /tmp/k{i}')
    r('('+';'.join(f'git -C {d} show {h}:{x}' for x in n)+f') | openssl enc -d -aes-256-cbc -pbkdf2 -pass file:/tmp/k{i} -out "{out}"; rm /tmp/k{i}')
if __name__=='__main__': get(sys.argv[1],sys.argv[2])
