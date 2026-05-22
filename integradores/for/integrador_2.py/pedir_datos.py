def pedir_nombre():
    nombre = input("Ingrese nombre: ")
    return nombre


def pedir_edad():
    edad = int(input("Ingrese edad (>=18): "))
    while edad < 18:
        edad = int(input("ERROR. Ingrese edad valida: "))
    return edad


def pedir_genero():
    genero = input("Ingrese genero (Masculino - Femenino - Otro): ")
    while genero != "Masculino" and genero != "Femenino" and genero != "Otro":
        genero = input("ERROR. Ingrese genero valido: ")
    return genero


def pedir_tecnologia():
    tecnologia = input("Ingrese tecnologia (IA, RV/RA, IOT): ")
    while tecnologia != "IA" and tecnologia != "RV/RA" and tecnologia != "IOT":
        tecnologia = input("ERROR. Ingrese tecnologia valida: ")
    return tecnologia


