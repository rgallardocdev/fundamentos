def controlErrores():
    try:
        numero=int(input("Introduzca un numero: "))
        print(f"Su numero es {numero}")
    except Exception as e:
        print("Mensaje de error:", e)
        print("Tipo de error:", type(e).__name__)
    finally:
        print(f"Esto es el final, haya error o no")
print(f"")

controlErrores()

print(f"")

