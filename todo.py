import cap
from g1 import *
for m in('g2','g3','g4'):
    try:exec(f'from {m} import *')
    except ModuleNotFoundError as e:
        if m not in str(e):raise
cap.cierra()
