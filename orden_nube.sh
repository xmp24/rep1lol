V=(de mc2 aow2); node hoja.mjs salida/$I.jpg 250 $(for i in $(seq 0 23); do python3 -c "print(\"${V[$I]}@\"+str($i*.47))"; done)
