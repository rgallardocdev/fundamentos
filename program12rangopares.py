print(f"")

numIni = int(input("Introduzca el nº inicial:"))
numFin = int(input("Introduzca el nº final:"))

if (numIni >= numFin):
    print(f"El nº inicial debe ser menor que el nº final")
else:
    for i in range(numIni,numFin+1):
        if(i%2 == 0):
            print(f"{i}")

print(f"")
