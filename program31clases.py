from models.persona import Persona
print("Programa de personas")
person = Persona("Alumno", "Python", 1996, "Suiza")
person1 = Persona("Otra", "Persona", 1850, "Francia")
person2 = Persona("Alumn 2", "Python 2", 1950, "España")
lista = [person, person1, person2]
for p in lista:
    print(p)
print("---------------------")
person.nombre = "Alumno"
person.apellidos = "Python"
person.pais = "España"
person.anyoNacimiento = 1999
print(person.getNombreCompleto())
print(f"Pais: {person.pais}, Año nacimiento: {person.anyoNacimiento}")
print(f"Edad: {person.getEdad()}")
print("Fin de programa")