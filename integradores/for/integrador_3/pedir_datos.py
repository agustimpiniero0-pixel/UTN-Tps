def pedir_nombre():
    return input("Ingrese nombre: ")


def pedir_edad():
    edad = int(input("Ingrese edad: "))
    while edad <= 0:
        edad = int(input("ERROR. Ingrese edad valida: "))
    return edad


def pedir_puntos():
    puntos = int(input("Ingrese puntos (0 a 60): "))
    while puntos < 0 or puntos > 60:
        puntos = int(input("ERROR. Ingrese puntos validos (0 a 60): "))
    return puntos


def pedir_partidos():
    partidos = int(input("Ingrese partidos ganados (0 a 35): "))
    while partidos < 0 or partidos > 35:
        partidos = int(input("ERROR. Ingrese partidos validos (0 a 35): "))
    return partidos


def pedir_saque():
    saque = input("Ingrese saque (plano, liftado, cortado): ")
    while saque != "plano" and saque != "liftado" and saque != "cortado":
        saque = input("ERROR. Ingrese saque valido: ")
    return saque


def pedir_categoria():
    cat = input("Ingrese categoria (elite, experto, avanzado): ")
    while cat != "elite" and cat != "experto" and cat != "avanzado":
        cat = input("ERROR. Ingrese categoria valida: ")
    return cat