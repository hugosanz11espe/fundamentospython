print("Validar Email")
email = input("Introduzca su email: ")
if (email.find("@") == -1):
    print("No existe @ en el mail")
elif (email.count(".") == 0):
    print("No existe punto en el mail")
elif (email.startswith("@") or email.endswith("@")):
    print("El email no puede comenzar ni finalizar con @")
elif (email.find(".") == 0 or email.endswith(".")):
    print("No puede haber punto al inicio o al final")
elif (email.count("@") > 1):
    print("El email solamente pude contener una @")
elif (email.find("@") > email.rfind(".")):
    print("Debe existir un punto despues de @")
else:
    ultimo_punto = email.rfind(".")
    dominio = email[ultimo_punto + 1:]
    longitud = len(dominio)
    if (longitud >= 2 and longitud <= 4):
        print("Email correcto")
    else:
        print("El dominio debe ser de 2 a 4 caracteres")
    print("Fin de programa")