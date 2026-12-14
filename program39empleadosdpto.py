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
print(f"Todos los departamentos");
#ejecuto la consulta
miCursor.execute(miSql);
for numero,nombre,localidad in miCursor:
    print(f"Id: {numero}, Nombre: {nombre}, Localidad: {localidad}");
print(f"");
#cierro el cursor
miCursor.close();

#-------- IMPORTANTE -----------------------------------------------
#--------  ESTO ES INCORRECTO --------------------------------------
# ----  YA QUE NO SE DEBE CONCATENAR PARA FORMAR CONSULTAS SQL -----

# #realizamos una consulta de seleccion de 
# # los empleados del departamento solicitado
# _numero = int(input(f"Introduzca el Nº de departamento:"));
# miCursor = miConnection.cursor();
# miSql = f"Select * from emp where dept_no ={_numero}"
# miCursor.execute(miSql);
# for row in miCursor:
#     print(f"Apellido: {row[1]} - Oficio: {row[2]} - Salario: {row[5]}")

# --- LA MANERA CORRECTA ES FORMAR LA CONSULTA SQL -------------------
# ----- MEDIANTE EL USO DE PARAMETROS --------------------------------

_numero = int(input(f"Introduzca el Nº de departamento:"));
miCursor = miConnection.cursor();
miSql = "Select * from emp where dept_no = :param1"
miCursor.execute(miSql,(_numero,));
for row in miCursor:
    print(f"Apellido: {row[1]} - Oficio: {row[2]} - Salario: {row[5]}")

#cerramos la conexion
miCursor.close();
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
