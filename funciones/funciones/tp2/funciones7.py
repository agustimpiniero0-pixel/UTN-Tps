def numero_primo(numero):

    if numero < 2:
        return False

    primo = True

    for i in range(2, numero):

        if numero % i == 0:
            primo = False
            break

    return primo

numero_primo(2)