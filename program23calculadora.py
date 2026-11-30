import libreria24calculadora as calculadora

print(f"")

num1 = int(input("ingrese un numero: "))
num2 = int(input("ingrese otro numero: "))
print(f"")
_opcion = 99
while (_opcion !=5):
    _opcion = calculadora.menu(num1,num2)

print(f"")