import oracledb
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
cursor = connection.cursor()
sql = "select max(doctor_no) + 1 as maximo from doctor"
cursor.execute(sql)
row = cursor.fetchone()
iddoctor = row[0]
cursor.close()
cursor = connection.cursor()

apellido = input("Apellido: ")
especialidad = input("Especialidad: ")
salario = int(input("Salario: "))
sql = "select hospital_cod, nombre from hospital"
cursor.execute(sql)

listahospitales = [] 
for id, nombre in cursor:
    print(f"{id} - {nombre}")
    listahospitales.append(id)
print("Seleccione un codigo de hospital")
idhospital = int(input())
cursor.close()
cursor = connection.cursor()
sql = "insert into doctor values (:idhospital, :id, :ape, :espe, :sal)"
cursor.execute(sql, (idhospital, iddoctor, apellido, especialidad, salario, ))
registros = cursor.rowcount
connection.commit()
cursor.close()
connection.close()
print("Fin de programa")