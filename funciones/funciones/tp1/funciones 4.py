def pedir_numero(desde, hasta):

    numero = int(input("Ingrese un numero en el rango de 1 a 10: "))

    while numero < desde or numero > hasta:
        numero = int(input("Error. Ingrese otro numero: "))

    print(numero)


pedir_numero(1, 10)