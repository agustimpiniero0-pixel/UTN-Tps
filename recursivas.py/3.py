def suma_digitos(n):
    if n < 10:          # caso base: un solo dígito
        return n
    else:
        return (n % 10) + suma_digitos(n // 10)

# Ejemplo
print(suma_digitos(1234))  # 10