print(f"")

import math

dias = ["sabado","domingo","lunes","martes","miercoles","jueves","viernes"]

dia = int(input("Introduzca el dia:"))
mes = int(input("Introduzca el mes:"))
anyo = int(input("Introduzca el año:"))

print(f"su fecha de nacimiento es: {dia}/{mes}/{anyo}")

if(mes == 1):
    mes = 13
    anyo = anyo - 1
elif(mes == 2):
    mes = 14
    anyo = anyo - 1

oper1 = math.trunc(((mes + 1) * 3) / 5)
oper2 = math.trunc(anyo/4)
oper3 = math.trunc(anyo/100)
oper4 = math.trunc(anyo/400)

valor = dia + (mes * 2) + anyo + oper1 + oper2 - oper3 + oper4 + 2

valor1 = math.trunc(valor/7)

valorFinal = valor - (valor1*7)

print(f"su dia nacimiento es el {dias[valorFinal]} ")