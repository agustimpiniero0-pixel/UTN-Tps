def pedir_nombre():
    return input("Nombre: ")


def pedir_edad():
    edad = int(input("Edad (0-100): "))
    while edad < 0 or edad > 100:
        edad = int(input("ERROR edad (0-100): "))
    return edad


def pedir_atencion():
    tipo = input("Tipo de atencion (urgencia/control/cirugia): ")
    while tipo != "urgencia" and tipo != "control" and tipo != "cirugia":
        tipo = input("ERROR tipo atencion: ")
    return tipo


def pedir_dias():
    dias = int(input("Dias internado (1-60): "))
    while dias < 1 or dias > 60:
        dias = int(input("ERROR dias (1-60): "))
    return dias


def pedir_costo():
    costo = float(input("Costo por dia (>0): "))
    while costo <= 0:
        costo = float(input("ERROR costo >0: "))
    return costo


def pedir_sexo():
    sexo = input("Sexo (F/M/NB): ")
    while sexo != "F" and sexo != "M" and sexo != "NB":
        sexo = input("ERROR sexo: ")
    return sexo


def pedir_obra_social():
    os = input("Tiene obra social (si/no): ")
    while os != "si" and os != "no":
        os = input("ERROR si/no: ")
    return os


def pedir_pago():
    pago = input("Pago (efectivo/tarjeta/transferencia): ")
    while pago != "efectivo" and pago != "tarjeta" and pago != "transferencia":
        pago = input("ERROR pago: ")
    return pago