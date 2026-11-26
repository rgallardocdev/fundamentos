print(f"")

num1 = int(input("ingrese un numero: "))
num2 = int(input("ingrese otro numero: "))
print(f"ha ingresado los numeros {num1} y {num2}")

if(num1 > num2):
    print(f"el numero {num1} es mayor que {num2}")
    print(f"sigo dentro del if")
elif(num1 < num2):
    print(f"el numero {num1} es menor que {num2}")
    print(f"sigo dentro del else")
else:
    print(f"el numero {num1} es igual que {num2}")

print(f"fin programa")

print(f"")