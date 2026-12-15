#nos traemos la clase de acceso a datos
from oracle46AccionesEnfermo import conexionOracle
miConexionOracle = conexionOracle(); 

inscripcion = input(f"Introduzca la inscripcion del enfermo a eliminar: ");
respuesta = miConexionOracle.eliminarEnfermo(inscripcion);
print (f"enfermos eliminados: {respuesta}");
print(f"");

inscripcion = input(f"Introduzca la inscripcion del enfermo a modificar: ");
apellido = input(f"Introduzca el apellido del enfermo a modificar: ");
respuesta = miConexionOracle.modificarEnfermo(inscripcion, apellido);
print (f"enfermos modicados: {respuesta}");
print(f"");


