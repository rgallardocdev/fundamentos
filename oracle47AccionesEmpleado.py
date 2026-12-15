import oracledb;

class ConexionOracle:
    #constructor
    def __init__(self):
        self.miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");

    #metodo para eliminar un empleado
    def eliminarEmpleado(self, idEmpleado):
        miCursor = self.miConnection.cursor();
        miSql = "delete from emp where emp_no = :param1";
        miCursor.execute(miSql,(idEmpleado,));
        self.miConnection.commit();
        registros = miCursor.rowcount;
        miCursor.close();
        return registros;

    #metodo para modificar un empleado (su salario)
    def modificarEmpleado(self, idEmpleado, salario):
        miCursor = self.miConnection.cursor();
        miSql = "Update emp set salario=:param1 where emp_no=:param2";
        miCursor.execute(miSql,(salario,idEmpleado,));
        self.miConnection.commit();
        registros = miCursor.rowcount;
        miCursor.close();
        return registros;

    #metodo para modificar varios empleados (su salario) de un departamento
    def modificarVariosEmpleados(self, idDepartamento, salario):
        miCursor = self.miConnection.cursor();
        miSql = "Update emp set salario = :param1 where dept_no = :param2";
        miCursor.execute(miSql,(salario,idDepartamento,));
        self.miConnection.commit();
        registros = miCursor.rowcount;
        return registros;

