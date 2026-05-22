def forma_pago_mas_usada(efectivo, tarjeta, transferencia):

    if efectivo > tarjeta and efectivo > transferencia:
        return "efectivo"

    elif tarjeta > transferencia:
        return "tarjeta"

    else:
        return "transferencia"