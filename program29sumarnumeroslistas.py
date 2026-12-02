
def laSuma(numeros):
    suma = 0
    for i in range(len(numeros)):
        numero = numeros[i]
        suma += int(numero)
    return suma

print(f"")
print(f"suma de los numeros introducidos por pantalla")
lista = ""
num = input("Introduzca un numero (0 para SALIR): ")
while (num != "0"):
    if(num.isdigit()):
        if (lista.find(num) == -1):
            lista += num
        else:
            print(f"el numero ya se ha introducido")
    num = input("Introduzca un numero (0 para SALIR): ")

print(f"")
print(f" la suma de los numeros introducidos '{lista}' es:", laSuma(lista))

print(f"")
print(f"suma de 6 conjuntos de numeros introducidos por pantalla y los guarda en un array")

textos = []

#version 1
# for i in range(1,7):
#     contenido = input(f"Introduzca una serie de numeros: ")
#     textos.append(contenido)

#version 2: controlar que en cada conjunto no haya series de numeros repetido
while (len(textos) < 6):
    contenido = input(f"Introduzca una serie de numeros: ")

    if (contenido in textos):
        print(f"{contenido} ya lo has escrito")
    else:
        textos.append(contenido)

for dato in textos:
    suma = laSuma(dato)
    print(f"la suma del conjunto de numeros '{dato}' es: {suma}")
