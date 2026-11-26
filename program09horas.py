print()

horas = int(input("ingrese el nº de horas trabajadas: "))
precioHora = int(input("ingrese el sueldo por hora: "))
limiteHoras = 36
precioHoraExtra = 2

sueldoBase = 0
sueldoExtra = 0
sueldoMensual = 0

#calculamos el sueldo base
sueldoBase = limiteHoras * precioHora

#calculamos el sueldo extra
if(horas > limiteHoras):
    sueldoExtra = (precioHora + precioHoraExtra) * (horas - limiteHoras)
elif(horas <= limiteHoras):
    sueldoExtra = 0

sueldoMensual = sueldoBase + sueldoExtra

print(f"el Nº de horas trabajadas es: {horas}")
print(f"el sueldo Base del empleado es: {sueldoBase}")
print(f"el sueldo extra del empleado es: {sueldoExtra}")
print(f"el sueldo total del mes es: {sueldoMensual}")

print()