from oracle47accionesempleados import ConexionOracleEmpleados
print("Acciones empleados oracle")
conexion = ConexionOracleEmpleados()
print("1.- Modificar salario empleado")
print("2.- Eliminar empleado")
print("3.- Incrementar salario departamento")
print("Seleccione una opcion")
opcion = int(input())
if (opcion == 1):
    id = int(input("Id del empleado: "))
    salario = int(input("Salario de empleado: "))
    respuesta = conexion.modificarSalarioEmpleado(id, salario)
    print(f"Registros modificados: {respuesta}")
elif (opcion == 2):
    id = int(input("Id del empleado a eliminar: "))
    respuesta = conexion.eliminarEmpleado(id)
    print(f"Registros eliminados: {respuesta}")
elif (opcion == 3):
    iddept = int(input("Id del departamento: "))
    incremento = int(input("Incremento salarial: "))
    respuesta = conexion.updateSalarioDepartamento(iddept, incremento)
    print(f"Empleados modificados: {respuesta}")
print("Fin de programa")