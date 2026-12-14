import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
print("Conectado a oracle")
sql = "select * from DEPT"
cursor = connection.cursor()
cursor.execute(sql)
row = cursor.fetchone()
print(row)
row = cursor.fetchone()
print(row)

cursor.close()
connection.close()
print("Fin de programa")
