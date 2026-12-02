from models.mes import miMes

# losMeses = ["ENERO", "FEBRERO", "MARZO", "ABRIL"]

# class Coche:
#     def __init__(self, marca):
#         self.marca = marca

# nombre_clase = "Coche"
# clase = globals()[nombre_clase]
# mi_coche = clase("Toyota")

print(f"")

print(f"Introduzca los datos para el mes de Enero")
tmpMaxima = int(input("Introduzca la temperatura maxima:"))
tmpMinima = int(input("Introduzca la temperatura minima:"))
mes1 = miMes("ENERO")
mes1.tmpMaxima = tmpMaxima
mes1.tmpMinima = tmpMinima

print(f"Introduzca los datos para el mes de Febrero")
tmpMaxima = int(input("Introduzca la temperatura maxima:"))
tmpMinima = int(input("Introduzca la temperatura minima:"))
mes2 = miMes("FEBRERO")
mes2.tmpMaxima = tmpMaxima
mes2.tmpMinima = tmpMinima

print(f"Introduzca los datos para el mes de Marzo")
tmpMaxima = int(input("Introduzca la temperatura maxima:"))
tmpMinima = int(input("Introduzca la temperatura minima:"))
mes3 = miMes("MARZO")
mes3.tmpMaxima = tmpMaxima
mes3.tmpMinima = tmpMinima

print(f"Introduzca los datos para el mes de Abril")
tmpMaxima = int(input("Introduzca la temperatura maxima:"))
tmpMinima = int(input("Introduzca la temperatura minima:"))
mes4 = miMes("ABRIL")
mes4.tmpMaxima = tmpMaxima
mes4.tmpMinima = tmpMinima

listaMeses = [mes1, mes2, mes3, mes4]

print(f"")
print(f"DATOS DE LOS MESES")
print(f"--------------------------------------------")
for _mes in listaMeses:
    print(f"{_mes.nombre}:")
    print(f"Temperatura maxima: {_mes.tmpMaxima}")
    print(f"Temperatura minima: {_mes.tmpMinima}")
    print(f"Temperatura media: {_mes.calcularTemperaturaMedia()}")
    print(f"--------------------------------------------")
