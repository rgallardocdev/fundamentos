print("Ejemplo de tuplas")
productos = ("Leche", "Cacao", "Avellanas", "Azucar")
print(f"Primer producto {productos[0]}")
print(f"Número productos: {len(productos)}")
#No podemos modificar, es inmutable
#productos[0] = "Leche desnatada"
#del productos[0]
#Podemos recorrer todos los elementos de un conjunto
for i in range(len(productos)):
    dato = productos[i]
    print(f"- {dato}")
#Tenemos bucles de referencia
for dato in productos:
    print(f"- {dato}")
print("Fin de programa")