def suma_naturales(numero):
    if numero == 0:  
        return 0
    else:
        return numero + suma_naturales(numero - 1)

print(suma_naturales(5))  