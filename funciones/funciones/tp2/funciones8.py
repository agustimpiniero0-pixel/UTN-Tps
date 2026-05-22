def numeros_primos(numero):

    cantidad_primos = 0

    for i in range(2, numero + 1):

        es_primo = True

        for j in range(2, i):

            if i % j == 0:
                es_primo = False
                break

        if es_primo:
            print(i)
            cantidad_primos += 1

    return cantidad_primos


print("Cantidad de primos:", numeros_primos(20))