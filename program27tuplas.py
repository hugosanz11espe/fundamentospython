print("Ejemplo de tuplas")
productos = ("Leche", "Cacao", "Avellanas", "Azucar")
print(f"Primer producto {productos[0]}")
print(f"Número productos: {len(productos)}")
for i in range(len(productos)):
    dato = productos[i]
    print(f"- {dato}")
for dato in productos:
    print(f"- {dato}")
print("Fin de programa")