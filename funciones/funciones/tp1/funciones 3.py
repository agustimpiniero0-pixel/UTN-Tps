def pedir_numero():
    numero = int(input("ingrese un numero:"))
    if numero % 2 == 0:
        numero = True
    else:
        numero = False

    print(numero)

pedir_numero()