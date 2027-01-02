V=(pl mc1 aow1 fr); node hoja.mjs salida/$I.jpg 500 $(python3 -c "
for t in ((0.2,0.75,2.7,4.5) if $I%2 else (1.45,3.1,8.8,11.1)): print(\"${V[$I]}@\"+str(t))")
