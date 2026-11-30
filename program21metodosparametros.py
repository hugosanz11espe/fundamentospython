def saludar(nombre):
    print(f"Que tal estas hoy, {nombre}?")
def mostrarDatos(dia, mes, año):
    print(f"Hoy es {dia} de {mes} del {año}")

print("ejemplo metodos parametros")
usuario = input("Dime tu nombre: ")
saludar(usuario)
mostrarDatos("30", "Septiembre", "2004")
print("FIN DE PROGRAMA")