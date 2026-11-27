print("Clase string")
texto = "primero python"
print(f"upper(): {texto.upper()}")
print(f"len(): {len(texto)}")
print(f"replace(o, @): {texto.replace("o", "@")}")
print(f"Letra 12: {texto[12]}")
print(f"find(py): {texto.find("py")}")
print(f"find(w): {texto.find("w")}")
print(f"startswith(A): {texto.startswith("A")}")
print(f"endswithh(on): {texto.endswith("on")}")
print(f"isdigit(): {texto.isdigit()}")
print(f"isalpha(): {texto.isalpha()}")
print(f"isalnum(): {texto.isalnum()}")
print(f"count(o): {texto.count("o")}")
print("----------------------------")
substring = texto[2:5]
print(f"texto[2:5]")
longitud = len(texto)
for i in range(longitud):
    letra = texto[i]
    print(f"letra[i]: {letra}")
print("Dame numeros: ")
aux = input()
if (aux.isdigit()):
    print(f"Has introducido numeros!!")
else:
    print(f"No me has dado numeros:(")
print("FIN DE PROGRAMA")