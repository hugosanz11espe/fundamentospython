import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("Introduzca la inscripcion de un enfermo: ")
sql = f"select * from ENFERMO where inscripcion = {data}"
cursor = connection.cursor()
cursor.execute(sql)
row = cursor.fetchone()
if (row):
    print(f"Apellido: {row[1]}, Direccion: {row[2]}")
else:
    print(f"No existe el enfermo {data}")
cursor.close()
connection.close()
print("Fin de program")