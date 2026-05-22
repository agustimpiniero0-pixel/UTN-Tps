def pedir_numero(numero):
    if numero % 2 == 0:
        numero = 'par'
    else:
        numero = 'impar'

    print('el numero es', numero)

pedir_numero(10)