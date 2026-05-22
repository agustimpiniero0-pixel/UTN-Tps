def numero(desde,hasta):
    numero1 = int(input("ingrese numero entre 10 y 100:"))
    while numero1 < desde or numero1 > hasta:
        numero1 = int(input("ERROR, ingrese numero otra vez:"))
    numero2 = int(input("ingrese otro numero entre 10 y 100:"))
    while numero2 < desde or numero2 > hasta:
        numero2 = int(input("ERROR, ingrese numero otra vez:"))
    
    def suma_o_resta(a,b):
        operacion = input("ingrese (s) para sumar o (r) para restar:")
        while operacion != "s" and operacion != "r":
            operacion = input('ERROR, ingrese un valor valido:')
        if operacion == "s":
            print("la suma de los numeros es igual a:", a + b)
        else:
            print("la resta de los numeros es igual a:", a - b)
        
    suma_o_resta(numero1,numero2)

numero(10,100)


    