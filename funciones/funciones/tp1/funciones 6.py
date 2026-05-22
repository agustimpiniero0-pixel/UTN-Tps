def numero(desde,hasta):
    numero1 = int(input("ingrese numero entre 1 y 100:"))
    while numero1 < desde or numero1 > hasta:
        numero1 = int(input("ERROR, ingrese numero otra vez:"))
    return numero1
    
def realizar_descuento(numero1):
        descuento = numero1 - (numero1 * 0.05)
        print("el numero con descuento seria:",descuento)

a = numero(1, 100)
realizar_descuento(a)
