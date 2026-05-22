from pedir_datos import *

cont_total = 0
dias_total = 0

bruto = 0
final = 0

cont_urgencia = 0
cont_control = 0
cont_cirugia = 0

dias_urgencia = 0
dias_control = 0
dias_cirugia = 0

mas_caro = 0
nombre_mas_caro = ""

suma_costos_dia = 0

efectivo = 0
tarjeta = 0
transferencia = 0

mas_10_dias = 0


while True:

    nombre = input("Nombre: ")

    edad = int(input("Edad (0-100): "))
    while edad < 0 or edad > 100:
        edad = int(input("ERROR edad (0-100): "))

    tipo = input("Tipo de atencion (urgencia/control/cirugia): ")
    while tipo != "urgencia" and tipo != "control" and tipo != "cirugia":
        tipo = input("ERROR tipo atencion: ")

    dias = int(input("Dias internado (1-60): "))
    while dias < 1 or dias > 60:
        dias = int(input("ERROR dias (1-60): "))

    costo_dia = float(input("Costo por dia (>0): "))
    while costo_dia <= 0:
        costo_dia = float(input("ERROR costo >0: "))

    sexo = input("Sexo (F/M/NB): ")
    while sexo != "F" and sexo != "M" and sexo != "NB":
        sexo = input("ERROR sexo: ")

    os = input("Tiene obra social (si/no): ")
    while os != "si" and os != "no":
        os = input("ERROR si/no: ")

    pago = input("Pago (efectivo/tarjeta/transferencia): ")
    while pago != "efectivo" and pago != "tarjeta" and pago != "transferencia":
        pago = input("ERROR pago: ")

    cont_total += 1
    dias_total += dias

    total_paciente = dias * costo_dia

    bruto += total_paciente

    if os == "si":
        total_paciente = total_paciente * 0.8

    final += total_paciente

    suma_costos_dia += costo_dia

    if tipo == "urgencia":
        cont_urgencia += 1
        dias_urgencia += dias
    elif tipo == "control":
        cont_control += 1
        dias_control += dias
    else:
        cont_cirugia += 1
        dias_cirugia += dias

    if total_paciente > mas_caro:
        mas_caro = total_paciente
        nombre_mas_caro = nombre

    if pago == "efectivo":
        efectivo += 1
    elif pago == "tarjeta":
        tarjeta += 1
    else:
        transferencia += 1

    if dias > 10:
        mas_10_dias += 1

    seguir = input("seguir? (s/n): ")
    if seguir == "n":
        break


if dias_total > 500:
    final = final * 0.9

promedio_costo_dia = suma_costos_dia / cont_total

if cont_urgencia >= cont_control and cont_urgencia >= cont_cirugia:
    tipo_mayor_dias = "urgencia"
elif cont_control >= cont_cirugia:
    tipo_mayor_dias = "control"
else:
    tipo_mayor_dias = "cirugia"

if efectivo >= tarjeta and efectivo >= transferencia:
    mas_usado = "efectivo"
elif tarjeta >= transferencia:
    mas_usado = "tarjeta"
else:
    mas_usado = "transferencia"


print("TOTAL BRUTO:", bruto)
print("TOTAL FINAL:", final)
print("URGENCIA:", cont_urgencia)
print("CONTROL:", cont_control)
print("CIRUGIA:", cont_cirugia)
print("TIPO CON MAS DIAS:", tipo_mayor_dias)
print("PACIENTE MAS CARO:", nombre_mas_caro)
print("PROMEDIO COSTO DIA:", promedio_costo_dia)
print("FORMA DE PAGO MAS USADA:", mas_usado)
print("MAS DE 10 DIAS:", mas_10_dias)