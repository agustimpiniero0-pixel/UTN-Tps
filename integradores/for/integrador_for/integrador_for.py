print("1) DEL 1 AL 10")
for i in range(1, 11):
    print(i)

print("2) DEL 10 AL 1")
for j in range(10, 0, -1):
    print(j)

print("3) CONTAR HASTA UN NUMERO")
numero = int(input("Ingrese numero: "))
for k in range(1, numero + 1):
    print(k)

print("4) TABLA DE MULTIPLICAR")
numero = int(input("Ingresá un número: "))
for i in range(11):
    print(numero, "x", i, "=", numero * i)

print("5) SUMA DE NUMEROS (CORTA EN 0)")
numero_total = 0
for i in range(10):
    numero = int(input("Ingrese numero: "))
    if numero == 0:
        break
    numero_total += numero
print("Suma total:", numero_total)

print("6) MULTIPLOS DE 3")
for i in range(1, 11):
    if i % 3 == 0:
        print(i)

print("7) DIVISORES")
numero = int(input("Ingrese numero: "))
divisores = 0
print("Los divisores son:")
for i in range(1, numero + 1):
    if numero % i == 0:
        divisores += 1
        print(i)
print("Cantidad de divisores:", divisores)

print("8) NUMERO PRIMO")
numero = int(input("Ingrese numero: "))

if numero <= 1:
    print("El numero NO es primo")
else:
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print("El numero es primo")
    else:
        print("El numero NO es primo")