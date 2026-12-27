cd /home/claude/p130; for c in ID US BR RU IT DE FR TR PK GB CA AU MX GT HN SV NI CR PA CU DO CO VE EC PE BO CL AR UY PY; do MAPA=0 nice python3 geo/anillo.py $c LK 2>&1 | grep anillo; done
