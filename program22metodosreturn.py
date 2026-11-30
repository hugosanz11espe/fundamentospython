def convertirMayusculas(texto):
    return texto.upper()

def convertirMinisculas(texto):
    return texto.lower()

def mostrarMenu():
    print("1.- Convertir a mayusculas")
    print("2.- Convertir a minusculas")
    print("Introduzca su opcion deseada")

print("Metodos return")
valor = input("Dame un texto cualquiera: ")
mostrarMenu()
opcion = int(input())
if (opcion == 1):
    valor = convertirMayusculas(valor)
elif (opcion == 2):
    valor = convertirMinisculas(valor)
print(f"Valor: {valor}")
print("FIN DEL PROGRAMA")