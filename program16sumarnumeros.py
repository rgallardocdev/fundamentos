print(f"")

texto = input("Introduzca numeros:")

import statistics

suma = 0
numPar = 0
sumaPar = 0
numImpar = 0
sumaImpar = 0
for i in range(len(texto)):
    if(texto[i].isdigit()):
        suma = suma + int(texto[i])
        if(int(texto[i]) % 2 == 0):
            numPar += 1
            sumaPar = sumaPar + int(texto[i])
        else:
            numImpar += 1
            sumaImpar  = sumaImpar + int(texto[i])

print(f"la suma de los numeros es: {suma}")
print(f"la media es:", suma/len(texto))

print(f"hay {numPar} numeros pares")
print(f"la suma de los numeros pares es: {sumaPar}")
print(f"hay {numImpar} numeros impares")
print(f"la suma de los numeros impares es: {sumaImpar}")

print(f"")