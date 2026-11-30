import libreria25validaciones as validacion

print(f"")

email = input("Ingrese su email: ")
if (validacion.validarEmail(email)):
    print(f"El email es correcto")
else:
    print(f"El email es incorrecto")

letra = input("Ingrese los numeros de su DNI: ")
print(f"la letra de su DNI es: {letra}")

print(f"")