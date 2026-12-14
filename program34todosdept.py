#primero importamos la libreria de oracle
import oracledb;

#el objeto connection nos pedira el user, password y servidor/bbdd
miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");
print(f"");
print(f"conectados a oracle");
print(f"");
#creamos un cursor para ejecutar la consulta
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select * from dept";

#si queremos sacar TODOS los datos de dicha consulta, utilizamos fetchall()
#ejecutamos la consulta, guardamos los resultados y pintamos los resultados
print(f"todos los registros de la tabla de departamentos");
miCursor.execute(miSql);
miRow = miCursor.fetchall();
print(miRow);
print(f"");

#podemos recorrer todos los registros con bucles for
print(f"recorremos todos los registros con bucle for");
miCursor.execute(miSql);
for row in miCursor:
    print(row);
print(f"");

#podemos guardar el contenido de los registros en variables con bucles for
print(f"recorremos todos los registros con bucle for");
miCursor.execute(miSql);
for numero,nombre,localidad in miCursor:
    print(f"Id: {numero}, Nombre: {nombre}, Localidad: {localidad}");
print(f"");

#podemos preguntar por una columna especifica, mediante el indice, dentro del for
print(f"pintamos una columna especifica dentro del bucle for");
miCursor.execute(miSql);
for row in miCursor:
    print(row[2]);

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
