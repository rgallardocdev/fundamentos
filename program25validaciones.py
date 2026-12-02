import libreria25validaciones as validacion

print(f"")
email = input("Introduzca su email: ")
if (validacion.validarEmail(email)):
    print(f"El email es correcto")
else:
    print(f"El email es incorrecto")
print(f"")

numerosDNI = int(input("Introduzca los numeros de su DNI: "))
letra = validacion.validarDNI(numerosDNI)
print(f"la letra de su DNI es: {letra}")
print(f"")

DNI = input("Introduzca su DNI completo: ")
if(validacion.comprobarDNI(DNI)):
    print(f"su DNI es correcto")
else:
    print(f"su DNI es incorrecto")
