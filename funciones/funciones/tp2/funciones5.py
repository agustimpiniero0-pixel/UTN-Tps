def numero_mas_grande(numero1,numero2,numero3):
    if numero1 > numero2 and numero1 > numero3:
        return numero1
    elif numero2 > numero1 and numero2 > numero3:
        return numero2
    else:
        return numero3

numero_mas_grande(40,50,30)