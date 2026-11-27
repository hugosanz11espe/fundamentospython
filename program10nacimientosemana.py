print("Calcular dia nacimiento")
print("Dia: ")
dia = int(input())
print("Mes: ")
mes = int(input())
anyo = int(input("Año de nacimiento: ")) 
if (mes ==1):
    mes = 13
    anyo = anyo - 1
elif (mes == 2):
    mes = 14
    anyo -= 1
op1 = int(((mes + 1) * 3) / 5)
op2 = anyo // 4
op3 = anyo // 100
op4 = anyo // 400
op5 = dia + (mes * 2) +anyo + op1 + op2 - op3 + op4 + 2
op6 = op5 // 7
resultado = op5 - (op6 * 7)
diasemana = ""
if (resultado == 0):
    diasemana = "SABADO"
elif (resultado == 1):
    diasemana = "DOMINGO"
elif (resultado == 2):
    diasemana = "LUNES"
elif (resultado == 3):
    diasemana = "MARTES"
elif (resultado == 4):
    diasemana = "MIERCOLES"
elif (resultado == 5):
    diasemana = "JUEVES"
elif (resultado == 6):
    diasemana = "VIERNES"
print(f"Resultado: {diasemana}")
print("FIN")