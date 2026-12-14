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

#si queremos sacar el primer resultado, utilizamos fetchone()
print(f"el primer registro de la tabla de departamentos");
miCursor.execute(miSql);
miRow = miCursor.fetchone();
print(miRow);
#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
