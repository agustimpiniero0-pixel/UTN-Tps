from pedir_datos import *

cont_elite_plano = 0
cont_experto = 0
cont_total = 0

suma_edad_avanzado = 0
cont_avanzado = 0

menor_edad = 9999
nombre_menor = ""
cat_menor = ""

saque_plano = 0
saque_liftado = 0
saque_cortado = 0


while True:

    nombre = input("Ingrese nombre: ")

    edad = int(input("Ingrese edad: "))
    while edad <= 0:
        edad = int(input("ERROR. Ingrese edad valida: "))

    puntos = int(input("Ingrese puntos (0 a 60): "))
    while puntos < 0 or puntos > 60:
        puntos = int(input("ERROR. Ingrese puntos validos: "))

    partidos = int(input("Ingrese partidos ganados (0 a 35): "))
    while partidos < 0 or partidos > 35:
        partidos = int(input("ERROR. Ingrese partidos validos: "))

    saque = input("Ingrese saque (plano, liftado, cortado): ")
    while saque != "plano" and saque != "liftado" and saque != "cortado":
        saque = input("ERROR. Ingrese saque valido: ")

    categoria = input("Ingrese categoria (elite, experto, avanzado): ")
    while categoria != "elite" and categoria != "experto" and categoria != "avanzado":
        categoria = input("ERROR. Ingrese categoria valida: ")

    cont_total += 1

    if categoria == "elite" and saque == "plano" and 19 <= edad <= 25:
        cont_elite_plano += 1

    if categoria == "experto":
        cont_experto += 1

    if categoria == "avanzado":
        suma_edad_avanzado += edad
        cont_avanzado += 1

    if puntos > 50:
        if edad < menor_edad:
            menor_edad = edad
            nombre_menor = nombre
            cat_menor = categoria

    if saque == "plano":
        saque_plano += 1
    elif saque == "liftado":
        saque_liftado += 1
    else:
        saque_cortado += 1

    seguir = input("Desea cargar otro jugador? (s/n): ")
    if seguir == "n":
        break


if cont_total > 0:
    porcentaje_experto = (cont_experto * 100) / cont_total
else:
    porcentaje_experto = 0

if cont_avanzado > 0:
    promedio_avanzado = suma_edad_avanzado / cont_avanzado
else:
    promedio_avanzado = 0

if saque_plano >= saque_liftado and saque_plano >= saque_cortado:
    saque_mas_usado = "plano"
elif saque_liftado >= saque_cortado:
    saque_mas_usado = "liftado"
else:
    saque_mas_usado = "cortado"


print("Cantidad elite plano:", cont_elite_plano)
print("Jugador menor con mas de 50 puntos:", nombre_menor, cat_menor)
print("Porcentaje experto:", porcentaje_experto)
print("Promedio edad avanzado:", promedio_avanzado)
print("Saque mas usado elite:", saque_mas_usado)