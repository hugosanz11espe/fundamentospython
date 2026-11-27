print("Suma de contenido texto pares")

while True:
    texto_numero = input("Introduce números separados por espacios: ")
    lista = texto_numero.split()

    if (len(lista) == 0):
        print("No has introducido nada")
        continue

    todos_numeros = True
    for elemento in lista:
        if (elemento.isdigit() == False):
            todos_numeros = False

    if (todos_numeros):
        #todo son números, salimos del bucle
        break
    print("Debes introducir solo números")

suma = 0
suma_pares = 0
suma_impares = 0
numero_pares = 0
numero_impares = 0
media = 0

cantidad = len(lista)
for elemento in lista:
    numero = int(elemento)
    suma += numero
    if (numero % 2 == 0):
        #par
        suma_pares += numero
        numero_pares += 1
    else:
        suma_impares += numero
        numero_impares += 1
media = suma / cantidad
print(f"Cantidad de números: {cantidad}")
print(f"Cantidad pares: {numero_pares}")
print(f"Cantidad impares: {numero_impares}")
print(f"Suma pares: {suma_pares}")
print(f"Suma impares: {suma_impares}")
print(f"Suma total: {suma}")
print(f"Media total: {media}")
print("Fin de programa")