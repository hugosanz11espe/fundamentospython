from models.mes import Mes

print("program clases mes")
tupla_meses = ("Enero", "Febrero", "Marzo", "SEPTIEMBRE")
lista_meses = []

for elem in tupla_meses:
    maximo = int(input(f"Temperatura maxima {elem}: "))
    minimo = int(input(f"Temperatura minima {elem}: "))
    mes = Mes()
    mes.nombre = elem
    mes.maxima = maximo
    mes.minima = minimo
    lista_meses.append(mes)
print("-------Datos almacenados------")
for mes in lista_meses:
    print(f"{mes.nombre}: Maxima: {mes.maxima}, Minima: {mes.minima}, Media: {mes.getMediaMensual()}")
print("Fin de programa")