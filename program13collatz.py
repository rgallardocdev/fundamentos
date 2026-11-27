print(f"")

numero = int(input("Introduzca un numero:"))

while (numero != 1):
    if (numero % 2 == 0):
        numero = numero // 2
    else:
        numero = (numero * 3) + 1
    print(f"{numero}")

print(f"")