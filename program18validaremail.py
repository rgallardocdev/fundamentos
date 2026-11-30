print(f"")

email = input("Ingrese su email: ")

if (email.find("@") == -1):
    print(f"El email debe tener una @")
elif (email.count(".") == 0):
    print(f"El email debe tener un punto")
elif (email.startswith("@") or email.endswith("@")):
    print(f"El email NO puede comenzar ni finalizar por una @")
elif (email.startswith(".") or email.endswith(".")):
    print(f"El email NO puede comenzar ni finalizar por una .")
elif (email.count("@") > 1):
    print(f"El email solo puede tener una @")
elif (email.find("@") > email.find(".")):
    print(f"El email debe tener un punto despues de la @")
else:
    ultimo_punto = email.rfind(".")
    dominio = email[ultimo_punto+1:]
    longitud = len(dominio)
    if (longitud>=2) or (longitud<=4):
        print(f"el email es correcto")
    else:
        print(f"el dominio debe tener entre 2 y 4 caracteres")


print(f"")