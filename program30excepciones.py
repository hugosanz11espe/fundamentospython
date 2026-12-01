def controlErrores():
    try:
     numero = int(input("Introduzca un numero: "))
     print(f"Su numero es: {numero}")
    except ValueError:
     print("No has introducido numeros")

print("Control de excepciones")
controlErrores()
print("fin de programa")