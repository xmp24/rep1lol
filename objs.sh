P=$1; E=$2; shift 2; for a in "$@"; do $PY obj.py $P $E $a 2>&1 | grep -E "CUADRO|rror|line"; done; bash cifra.sh ob
