#primero importamos la libreria de oracle
import oracledb;

#el objeto connection nos pedira el user, password y servidor/bbdd
miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");
print(f"");
print(f"conectados a oracle");
print(f"");

#pedimos datos al usuario:
miDato = int(input(f"Introduzca el Nº de departamento: "));
print(f"");

#creamos un cursor para ejecutar la consulta
miCursor = miConnection.cursor();
#creamos una consulta
miSql = f"select * from dept where dept_no={miDato}";
#ejecutamos la consulta
miCursor.execute(miSql);
miRow = miCursor.fetchone();
if (not miRow):
    print(f"no se ha encontrado el departamento");
else:
    print(f"el departamento es: {miRow}");
print(f"");

#tambien podemos recorrer todos los registros de la consulta
#para ir preguntando por un dato en concreto
#ejecutamos la consulta
miCursor.execute(miSql);
for numero,nombre,localidad in miCursor:
    if( numero == miDato):
        print(f"encontrado el departamento: {numero} {nombre} {localidad}");
        break;
    else:
        print(f"no se ha encontrado el departamento");
        break;
print(f"");

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
