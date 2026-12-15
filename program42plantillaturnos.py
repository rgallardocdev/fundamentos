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
miSql = "select turno, CASE TURNO WHEN 'T' THEN 'TARDE' WHEN 'M' THEN 'MAÑANA' ELSE 'NOCHE' END AS VALOR from plantilla group by turno";
#ejecuto la consulta
miCursor.execute(miSql);
turnos = [];
contador = 1;
for row in miCursor:
    print(f"· ({contador}) {row[1]}");
    turnos.append(row[0]);
    contador += 1;
opcion = int(input(f"¿Qué turno desea mostrar?"));
turnoSeleccionado=turnos[opcion - 1];
#Cierro el cursor
miCursor.close();
print(f"");

#creamos un cursor 
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select apellido from plantilla where turno=:param1";
#ejecuto la consulta
miCursor.execute(miSql,(turnoSeleccionado,));
for row in miCursor:
    print(f"Apellido: {row[0]}");
print(f"");

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
