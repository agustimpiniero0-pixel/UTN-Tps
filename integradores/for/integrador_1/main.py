from pedir_datos import *
from calculos import *
from pago_mas_usado import *

contador = 0

precio_total = 0
cantidad_total = 0
total_precio_unitario = 0

efectivo = 0
tarjeta = 0
transferencia = 0


while contador < 25:

    print(f"\n--- VENTA {contador + 1} ---")

    tipo = pedir_tipo_producto()
    cantidad = pedir_cantidad()
    precio_unitario = pedir_precio_unitario()
    pago = pedir_forma_pago()

    precio = calcular_precio(precio_unitario, cantidad, pago)

    precio_total += precio
    cantidad_total += cantidad
    total_precio_unitario += precio_unitario

    if pago == "efectivo":
        efectivo += 1
    elif pago == "tarjeta":
        tarjeta += 1
    else:
        transferencia += 1

    print("Precio de esta venta:", precio)

    contador += 1


precio_final = aplicar_descuento_final(precio_total, cantidad_total)

promedio = total_precio_unitario / 25

mas_usada = forma_pago_mas_usada(efectivo, tarjeta, transferencia)

print("\n===== RESULTADOS FINALES =====")
print("Total bruto:", precio_total)
print("Total con descuento:", precio_final)
print("Promedio precio unitario:", promedio)
print("Forma de pago mas usada:", mas_usada)