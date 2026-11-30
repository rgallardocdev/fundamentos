def sumar(num1,num2):
    suma = num1 + num2
    return suma

def restar(num1,num2):
    resta = num1 - num2
    return resta

def multiplicar(num1,num2):
    multi = num1 * num2
    return multi

def dividir(num1,num2):
    divi = num1 / num2
    return divi

def menu(num1,num2):
    print(f"¿que operacion desea hacer?")
    print(f"1)suma")
    print(f"2)resta")
    print(f"3)multiplicacion")
    print(f"4)dividir")
    print(f"5)SALIR")
    print(f"")
    _opcion = int(input("ingrese la opcion:"))

    if (_opcion == 1):
        print(f"----------------------------------------------------------")
        print(f"el resultado de {num1} + {num2} es:", sumar(num1,num2))
        print(f"----------------------------------------------------------")
    elif (_opcion == 2):
        print(f"----------------------------------------------------------")
        print(f"el resultado de {num1} - {num2} es:", restar(num1,num2))
        print(f"----------------------------------------------------------")
    elif (_opcion == 3):
        print(f"----------------------------------------------------------")
        print(f"el resultado de {num1} * {num2} es:",multiplicar(num1,num2))
        print(f"----------------------------------------------------------")
    elif (_opcion == 4):
        print(f"----------------------------------------------------------")
        print(f"el resultado de {num1} / {num2} es:",dividir(num1,num2))
        print(f"----------------------------------------------------------")        
    elif (_opcion == 5):
        print(f"----------------------------------------------------------")
        print(f"-------------- que tenga un buen dia ---------------------")
        print(f"----------------------------------------------------------")
    else:
        print(f"----------------------------------------------------------")
        print(f"-------------- !! OPCION INCORRECTA ----------------------")
        print(f"----------------------------------------------------------")
    print(f"")
    return _opcion