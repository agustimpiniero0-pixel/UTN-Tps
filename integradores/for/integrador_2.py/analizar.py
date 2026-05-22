def analizar_ia_iot_masculinos(edad, genero, tecnologia):
    if genero == "Masculino" and 25 <= edad <= 50 and (tecnologia == "IOT" or tecnologia == "IA"):
        return 1
    return 0


def analizar_no_ia(genero, edad, tecnologia):
    if tecnologia != "IA" and (genero != "Femenino" or (33 <= edad <= 40)):
        return 1
    return 0


def es_masculino(edad, genero):
    if genero == "Masculino":
        return 1
    return 0