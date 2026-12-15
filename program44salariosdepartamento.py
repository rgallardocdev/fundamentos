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
miSql = "select * from dept";
#ejecuto la consulta
miCursor.execute(miSql);

dptos = [];
contador = 1;
for row in miCursor:
    print(f"· ({contador}) {row[1]} - {row[2]}");
    dptos.append(row[0]);
    contador += 1;
print(f"");
opcion = int(input(f"Seleccione una opcion de departamento: "));
turnoSeleccionado=dptos[opcion - 1];
#Cierro el cursor
miCursor.close();
print(f"");
_incremento = int(input(f"Introduzca el incremento:"));

miCursor = miConnection.cursor();
miSql = "update emp set salario = salario + :param1 where dept_no = :param2";
_iddpto = dptos[opcion - 1];
miCursor.execute(miSql,(_incremento,_iddpto));
registrosAfectados = miCursor.rowcount;
if(registrosAfectados) > 0:
    print(f"Registros modificados: {registrosAfectados}");
else:
    print(f"No se ha modificado ningun registro");
#hacemos commit o rolback segun sea lo que queramos
miConnection.commit();
# miConnection.rollback();

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
