print("Ejemplos de listas")
lista_nombres = ["Adrian", "Lucia", "Sofia", "Carlos", "Diana", "Antonia"]
#Podemos acceder a los datos mediante su posición.
print(f"Primer nombre: {lista_nombres[0]}")
#Podemos añadir un elemento al final
lista_nombres.append("El nuevo")
print(f"Ultimo elemento: {lista_nombres[6]}")
#Longitud de los datos
longitud = len(lista_nombres)
print(f"Número de elementos en nombres: {longitud}")
#Insertamos un nuevo nombre en la posición 0
lista_nombres.insert(0, "El Primero")
print(f"Primer elemento de nombres: {lista_nombres[0]}")
print(f"Segundo elemento de nombres: {lista_nombres[1]}")
#Eliminamos por un objeto, si no lo encuentra, lanza error
lista_nombres.remove("El Primero")
print(f"Primer elemento de nombres: {lista_nombres[0]}")
#Podemos eliminar por posición, si el indice no existe, lanza error
lista_nombres.pop(0)
print(f"Primer elemento de nombres: {lista_nombres[0]}")
#Podemos eliminar un rango de elementos, no se incluye la ultima posicion
print(lista_nombres)
del lista_nombres[1:3]
print(lista_nombres)
#Podemos borrar toda la lista
lista_nombres.clear()
print(lista_nombres)
lista_numeros = [9,4,6,22,544,66]
#Ordenamos la lista de forma ascendente
lista_numeros.sort()
print("--------NUMEROS ASCENDENTE------")
print(lista_numeros)
#Ordenamos la lista de forma descendente
lista_numeros.sort(reverse=True)
print("-----DESCENDENTE-----")
print(lista_numeros)
print("Fin de programa")