from oracle47AccionesEmpleado import ConexionOracle
miConexionOracle = ConexionOracle(); 

titulo = "MENÚ PRINCIPAL"
usuario = "Invitado"

while True:
    print(f"\n-------- {titulo} ({usuario}) --------")
    print(f"1. Modificar salario empleado")
    print(f"2. Eliminar empleado")
    print(f"3. Modificar salario empleados por Dpto.")
    print(f"4. Salir")

    opcion = input("Elige una opción (1-4): ").strip()

    if opcion == "1":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 1.")
        _idEmpleado = input("Introduzca el id del empleado: ");
        _salario = input("Introduzca el nuevo salario: ");
        registros = miConexionOracle.modificarEmpleado(_idEmpleado,_salario);
        print(f"se ha/n modificado {registros} registro/s");
    elif opcion == "2":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 2.")
        _idEmpleado = input("Introduzca el id del empleado: ");
        registros = miConexionOracle.eliminarEmpleado(_idEmpleado);
        print(f"se ha/n eliminado {registros} registro/s");
    elif opcion == "3":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 3.")
        _idDpto = int(input("Introduzca el Nº de departamento: "));
        _salario = input("Introduzca el nuevo salario: ");
        registros = miConexionOracle.modificarVariosEmpleados(_idDpto,_salario);   
        print(f"se ha/n modificado {registros} registro/s");     
    elif opcion == "4":
        print(f"\n¡Hasta luego, {usuario}!\n")
        break
    else:
        print(f"\nLa opción '{opcion}' no es válida. Introduce un número del 1 al 4.")

