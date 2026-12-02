print(f"")

lista = []

num = input("Introduzca un numero (0 para SALIR): ")
while (num != "0"):
    if(num.isdigit()):
        lista.append(num)
    num = input("Introduzca un numero (0 para SALIR): ")

if (len(lista) > 0):
    print(f"")
    print(f"los numeros introducidos son: {lista}")

    lista.sort()

    print(f"")
    numero = len(lista)
    print(f"")
    print(f"el numero menor es: {lista[0]}")
    print(f"el numero mayor es: {lista[numero - 1]}")
else:
    print(f"No ha introducido numeros")