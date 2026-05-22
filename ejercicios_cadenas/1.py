def contar_letra(letra, cadena):

    contador = 0

    for caracter in cadena:

        if caracter == letra:
            contador += 1

    return contador


resultado = contar_letra('a', 'banana')

print(resultado)