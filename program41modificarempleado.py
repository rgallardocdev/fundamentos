#primero importamos la libreria de oracle
import oracledb;

#el objeto connection nos pedira el user, password y servidor/bbdd
miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");
print(f"");
print(f"conectados a oracle");
print(f"");

#creamos un cursor 
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select oficio from emp group by oficio";
#ejecuto la consulta
miCursor.execute(miSql);
for row in miCursor:
    print(f"·{row[0]}");
#Cierro el cursor
miCursor.close();
print(f"");

#Modificamos un registro
_numero = input(f"Introduzca el incremento de sueldo:");
_oficio = input(f"Introduzca el nombre del oficio:");
print(f"")
#creo el cursor
miCursor = miConnection.cursor();
#creo la consulta, con PARAMETROS
miSql = "UPDATE EMP e SET SALARIO = SALARIO + :param1 WHERE E.OFICIO = :param2";
#ejecuto la consulta
miCursor.execute(miSql, (_numero,_oficio,));
registrosAfectados = miCursor.rowcount;
if(registrosAfectados) > 0:
    print(f"Registros modificados: {registrosAfectados}");
else:
    print(f"No se ha modificado ningun registro");

#hacemos commit o rolback segun sea lo que queramos
miConnection.commit();
# miConnection.rollback();

print(f"")

#creamos un cursor 
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select * from emp";
#ejecuto la consulta
miCursor.execute(miSql);
for row in miCursor:
    print(f"Apellido: {row[1]}, Oficio: {row[2]}, Salario: {row[5]}");
print(f"");

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
