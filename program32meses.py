from models.mes import miMes

try:
    losMeses = ["ENERO", "FEBRERO", "MARZO", "ABRIL"]
    listaMeses = []

    for _mes in losMeses:
        print(f"Introduzca los datos para el mes de {_mes}")
        tmpMaxima = int(input("Introduzca la temperatura maxima:"))
        tmpMinima = int(input("Introduzca la temperatura minima:"))
        mes = miMes(_mes)
        mes.tmpMaxima = tmpMaxima
        mes.tmpMinima = tmpMinima
        listaMeses.append(mes)

    print(f"")
    print(f"DATOS DE LOS MESES")
    print(f"--------------------------------------------")
    for _mes in listaMeses:
        print(f"{_mes.nombre}:")
        print(f"Temperatura maxima: {_mes.tmpMaxima}")
        print(f"Temperatura minima: {_mes.tmpMinima}")
        print(f"Temperatura media: {_mes.calcularTemperaturaMedia()}")
        print(f"--------------------------------------------")

except Exception as e:
    print("Mensaje de error:", e)
    print("Tipo de error:", type(e).__name__)