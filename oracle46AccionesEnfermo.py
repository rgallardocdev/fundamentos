import oracledb;

class conexionOracle:
    #En el constructor creamos la conexion
    def __init__(self):
        self.miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");

    #Creamos un metodo para eliminar un enfermo
    def eliminarEnfermo(self, inscripcion):
        #creamos un cursor para ejecutar la consulta
        miCursor = self.miConnection.cursor();
        #creamos la consulta del metodo
        miSql = "delete from enfermo where inscripcion=:param1";
        #ejecutamos la consulta
        miCursor.execute(miSql,(inscripcion,));
        #hacemos commit
        self.miConnection.commit();
        registros = miCursor.rowcount;
        #cerramos el cursor
        miCursor.close();

        #devolvemos, OPCIONALMENTE, el numero de registros afectados
        return registros;

    #Creamos un metodo para modificar un enfermo (su apellido)
    def modificarEnfermo(self, inscripcion, apellido):
        miCursor = self.miConnection.cursor();
        miSql = "update enfermo set apellido=:param1 where inscripcion=:param2";
        miCursor.execute(miSql,(apellido,inscripcion,));
        self.miConnection.commit();
        registros = miCursor.rowcount;
        miCursor.close();
        return registros;





