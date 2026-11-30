print(f"")

texto = input("Introduzca numeros:")
suma = 0
numPar = 0
sumaPar = 0
numImpar = 0
sumaImpar = 0

while(texto.isdigit() == False):
    texto = input("Introduzca numeros:")

for i in range(len(texto)):
    if(texto[i].isdigit()):
        suma = suma + int(texto[i])
        if(int(texto[i]) % 2 == 0):
            numPar += 1
            sumaPar += int(texto[i])
        else:
            numImpar += 1
            sumaImpar += int(texto[i])
    else:
        print(f"no se ha introducido numeros")
        texto = input("Introduzca numeros:")

print(f"la suma de los numeros es: {suma}")
print(f"la media es:", suma/len(texto))
print(f"hay {numPar} numeros pares")
print(f"la suma de los numeros pares es: {sumaPar}")
print(f"hay {numImpar} numeros impares")
print(f"la suma de los numeros impares es: {sumaImpar}")

print(f"")