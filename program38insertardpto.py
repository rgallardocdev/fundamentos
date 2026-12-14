#primero importamos la libreria de oracle
import oracledb;

#el objeto connection nos pedira el user, password y servidor/bbdd
miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");
print(f"");
print(f"conectados a oracle");
print(f"");

#recorremos todos los registros con bucles for
#creamos un cursor 
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select * from dept";
print(f"recorremos todos los departamentos");
#ejecuto la consulta
miCursor.execute(miSql);
for numero,nombre,localidad in miCursor:
    print(f"Id: {numero}, Nombre: {nombre}, Localidad: {localidad}");
print(f"");
#cierro el cursor
miCursor.close();

#Insertamos un registro
_numero = input(f"Introduzca el Nº de departamento:");
_nombre = input(f"Introduzca el nombre:");
_localidad = input(f"Introduzca la localidad:");
print(f"")
#creo el cursor
miCursor = miConnection.cursor();
#creo la consulta
miSql = f"INSERT INTO dept values('{_numero}','{_nombre}','{_localidad}')";
#ejecuto la consulta
miCursor.execute(miSql);
registrosAfectados = miCursor.rowcount;
if(registrosAfectados) > 0:
    print(f"Registros insertados: {registrosAfectados}");
else:
    print(f"No se ha insertado ningun registro");

#hacemos commit o rolback segun sea lo que queramos
miConnection.commit();
# miConnection.rollback();
#cerramos el cursor
miCursor.close()
print(f"")

#recorremos todos los registros con bucles for
#creamos un cursor 
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select * from dept";
print(f"recorremos todos los departamentos");
#ejecuto la consulta
miCursor.execute(miSql);
for numero,nombre,localidad in miCursor:
    print(f"Id: {numero}, Nombre: {nombre}, Localidad: {localidad}");
print(f"");

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
