def sumar_nombre():
    
    lista = []
    contador = 10
    while contador != 0:
        nombre = input('Ingrese nombre:')
        lista.append(nombre) 
        contador -= 1

    return lista

def agregar_numero():
    lista = []
    contador = 4

    while contador != 0:
        numero = int(input('Ingrese numero:'))
        posicion = int(input('Ingrese su posicion:'))

        lista.insert(posicion, numero)

        contador -= 1
    
    return lista

def pedir_numeros():

    lista = []
    contador = 0

    while contador < 10:

        numero = int(input('Ingrese un número entre 1 y 100: '))

        while numero < 1 or numero > 100:
            numero = int(input('Numero fuera de rango. Ingrese un número entre 1 y 100: '))

        lista.append(numero)
        contador += 1

    return lista