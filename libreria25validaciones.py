def validarEmail(email):

    estado = False

    if (email.find("@") == -1):
        estado = False
    elif (email.count(".") == 0):
        estado = False
    elif (email.startswith("@") or email.endswith("@")):
        estado = False
    elif (email.startswith(".") or email.endswith(".")):
        estado = False
    elif (email.count("@") > 1):
        estado = False
    else:
        ultimo_punto = email.rfind(".")
        dominio = email[ultimo_punto+1:]
        longitud = len(dominio)
        if (longitud>=2) or (longitud<=4):
            estado = True   
        else:
            estado = False
    return estado

def validarDNI(numero):
    tabla = ["T","R","W","A","G","M","Y","F","P","D","X","B","N","J","Z","S","Q","V","H","L","C","K","E","T"]
    resto = int(numero) % 23
    return tabla[resto]

def comprobarDNI(dni):
    tabla = ["T","R","W","A","G","M","Y","F","P","D","X","B","N","J","Z","S","Q","V","H","L","C","K","E","T"]
    numeros = ""
    letra = dni[len(dni)-1].upper()
    for i in range(len(dni)):
        if (dni[i].isdigit()):
            numeros += dni[i]
    resto = int(numeros) % 23

    if (tabla[resto] == letra):
        return True
    else:
        return False
