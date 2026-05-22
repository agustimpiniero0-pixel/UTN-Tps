def calcular_precio(precio_unitario, cantidad, forma_pago):

    precio = precio_unitario * cantidad

    if forma_pago == "efectivo":

        descuento = precio * 0.05
        precio = precio - descuento

    return precio


def aplicar_descuento_final(precio_total, cantidad_total):

    if cantidad_total > 400:
        return precio_total - (precio_total * 0.2)

    elif cantidad_total > 200:
        return precio_total - (precio_total * 0.1)

    else:
        return precio_total