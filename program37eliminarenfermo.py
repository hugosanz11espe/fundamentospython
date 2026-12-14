import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("Introduzca inscripcion para eliminar un enfermo: ")
sql = f"delete from ENFERMO where inscripcion = {data}"
cursor = connection.cursor()
cursor.execute(sql)

registros = cursor.rowcount
print(f"Registros eliminados: {registros}")
connection.commit()
cursor.close()

sql = "select * from ENFERMO"
cursor = connection.cursor()
cursor.execute(sql)
for enfermo in cursor:
    print(f"Inscripcion: {enfermo[0]}, Apellido: {enfermo[1]}")


cursor.close()
connection.close()
print("Fin de programa")