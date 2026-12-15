#primero importamos la libreria de oracle
import oracledb;

#el objeto connection nos pedira el user, password y servidor/bbdd
miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");
print(f"");
print(f"conectados a oracle");
print(f"");

# CURSOR que obtiene los hospitales -------------------------------------------------------------
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "select * from hospital";
#ejecuto la consulta
miCursor.execute(miSql);
hospitales = [];
contador = 1;
for row in miCursor:
    print(f"· ({contador}) {row[1]} - {row[2]}");
    hospitales.append(row[0]);
    contador += 1;
print(f"");
opcion = int(input(f"Seleccione el hospital del doctor: "));
_idHospital = int(hospitales[opcion - 1]);
#Cierro el cursor
miCursor.close();
print(f"");
# -------------------------------------------------------------------------------------------------

print(f"Datos del nuevo doctor");
print(f"-------------------------");
_apellido = input(f"Introduzca el Apellido: ");
_salario = int(input(f"Introduzca el Salario: "));

#cursor que obtiene las especialidades del doctor ----------------------------------------------
miCursor = miConnection.cursor();
#creamos una consulta
miSql = "SELECT d.ESPECIALIDAD  FROM DOCTOR d GROUP BY d.ESPECIALIDAD ";
#ejecuto la consulta
miCursor.execute(miSql);
hospitales = [];
contador = 1;
for row in miCursor:
    print(f"· ({contador}) {row[0]}");
    hospitales.append(row[0]);
    contador += 1;
print(f"");
opcion = int(input(f"Introduzca la Especialidad: "));
especialidaSeleccionada=hospitales[opcion - 1];
#Cierro el cursor
miCursor.close();
print(f"");
# --------------------------------------------------------------------------------------------

# CURSOR que realiza la consulta de accion de INSERTAR -----------------------------------------
miCursor = miConnection.cursor();
miSql = "INSERT INTO DOCTOR values(:param1,(SELECT max(d.doctor_no) + 1 FROM DOCTOR d), :param2, :param3, :param4)";
miCursor.execute(miSql,(_idHospital,_apellido,especialidaSeleccionada,_salario,));

registrosAfectados = miCursor.rowcount;
if(registrosAfectados) > 0:
    print(f"Registros insertados: {registrosAfectados}");
else:
    print(f"No se ha insertado ningun registro");
#hacemos commit o rolback segun sea lo que queramos
miConnection.commit();
# miConnection.rollback();
miCursor.close();
# ----------------------------------------------------------------------------------------------

#cerramos la conexion
miConnection.close();
print(f"");
print(f"cerramos la conexion");
print(f"");
