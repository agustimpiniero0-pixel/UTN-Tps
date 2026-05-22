from pedir_datos import *
from analizar import *

contador = 0

cont_ia_iot = 0
cont_no_ia = 0
cont_total = 0

edad_max_masculino = 0
nombre_max = ""
tecno_max = ""

while contador < 10:

    nombre = pedir_nombre()
    edad = pedir_edad()
    genero = pedir_genero()
    tecnologia = pedir_tecnologia()

    cont_total += 1

    cont_ia_iot += analizar_ia_iot_masculinos(edad, genero, tecnologia)

    cont_no_ia += analizar_no_ia(genero, edad, tecnologia)

    if genero == "Masculino":
        if edad > edad_max_masculino:
            edad_max_masculino = edad
            nombre_max = nombre
            tecno_max = tecnologia

    contador += 1

porcentaje_no_ia = (cont_no_ia * 100) / cont_total

print(cont_ia_iot)
print(porcentaje_no_ia)
print(nombre_max)
print(tecno_max)