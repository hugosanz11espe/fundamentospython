import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
sql = "select * from DEPT"
cursor = connection.cursor()
cursor.execute(sql)
for numero, nombre, localidad in cursor:
    print(f"Id: {numero}, nombre: {nombre}, localidad: {localidad}")

    
for row in cursor:
    print(row)
    print(row[2])



cursor.close()
connection.close()
print("Fin de programa")