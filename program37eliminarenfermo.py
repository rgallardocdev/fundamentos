#primero importamos la libreria de oracle
import oracledb;

#el objeto connection nos pedira el user, password y servidor/bbdd
miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");
print(f"");
print(f"conectados a oracle");
print(f"");
#creamos un cursor para ejecutar la consulta
miCursor = miConnection.cursor();

#podemos guardar el contenido de los registros en variables con bucles for
#creamos una consulta
print(f"recorremos todos los registros con bucle for");
miSql = f"select * from enfermo";
miCursor.execute(miSql);
for row in miCursor:
    print(f"Inscripcion: {row[0]}, Apellido: {row[1]}, Direccion: {row[2]}");
print(f"");

#pedimos datos al usuario:
miDato = input(f"Introduzca el Nº de Inscripcion: ");
print(f"");

#creamos una consulta
miSql = f"delete enfermo where inscripcion={miDato}";
#ejecutamos la consulta
miCursor.execute(miSql);
registrosAfectados = miCursor.rowcount;
if(registrosAfectados) > 0:
    print(f"Registros eliminados: {registrosAfectados}");
else:
    print(f"No se ha eliminado ningun registro");

#hacemos commit o rolback segun sea lo que queramos
miConnection.commit();
# miConnection.rollback();

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
