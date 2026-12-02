print(f"")
tabla = ("T","R","W","A","G","M","Y","F","P","D","X","B","N","J","Z","S","Q","V","H","L","C","K","E","T")
dni = input("Ingrese su DNI: ")
numeros = ""
letra = dni[len(dni)-1].upper()
# print(f"{letra}")
for i in range(len(dni)):
    if (dni[i].isdigit()):
        numeros += dni[i]
# print(f"{numeros}")
resto = int(numeros) % 23
# print(f"{resto}")

if (tabla[resto] == letra):
    print(f"la letra es correcta")
else:
    print(f"la letra es incorrecta")

salir = input("pulse ENTER para finalizar")