# import models.persona as persona
from models.persona import miPersona

person = miPersona(1999)
person.nombre = "Pablo"
person.apellidos = "Martinez"
person.pais = "España"

person1 = miPersona(1995)
person1.nombre = "Maria"
person1.apellidos = "Garcia"
person1.pais = "Italia"

person2 = miPersona(1982)
person2.nombre = "Pedro"
person2.apellidos = "Leon"
person2.pais = "Francia"

lista = [person, person1, person2]

print(person.getNombreCompleto("parametro q mando al metodo"))
print(f"Pais: {person.pais}, Año nacimiento: {person.anyonacimiento}")
print(f"Edad: {person.getEdad()}")

#si llamamos a la instancia (person) de la clase miPersona,
# nos devuelve el nombre y apellidos definidos en el metodo __str__

#podemos imprimir una instancia
print(person) 

#podemos imprimir todas las instancias
#que he guardado previamente en una lista
print("lista de personas:")

for p in lista:
    print(p)



