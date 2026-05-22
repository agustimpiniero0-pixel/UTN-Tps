def pedir_tipo_producto():

    tipo = input("Ingrese tipo de producto (limpieza, perfumeria, alimento): ")

    while tipo != "alimento" and tipo != "limpieza" and tipo != "perfumeria":

        print("ERROR")
        tipo = input("Ingrese tipo de producto valido: ")

    return tipo


def pedir_cantidad():

    cantidad = int(input("Ingrese cantidad de unidades: "))

    while cantidad <= 0 or cantidad > 20:

        print("ERROR")
        cantidad = int(input("Ingrese cantidad valida: "))

    return cantidad


def pedir_precio_unitario():

    precio = int(input("Ingrese precio unitario: "))

    while precio <= 0:

        print("ERROR")
        precio = int(input("Ingrese precio unitario valido: "))

    return precio


def pedir_forma_pago():

    pago = input("Ingrese forma de pago (efectivo, tarjeta, transferencia): ")

    while pago != "efectivo" and pago != "tarjeta" and pago != "transferencia":

        print("ERROR")
        pago = input("Ingrese forma de pago valida: ")

    return pago