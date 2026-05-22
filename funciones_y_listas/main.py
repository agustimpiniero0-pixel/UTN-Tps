from lista_personas import *
from menu import *
from listar_datos import *
from ordenamiento_funciones import *

def mostrar_lista(lista):

    for i in lista:
        print(i)
        print('--------------')


def opciones():

    menu = menu_opciones()

    while menu != '0':
        if menu == '1':
            mostrar_lista(nombres)
        elif menu == '2':
            usuarios_mexico(nombres, telefonos, mails, address, postalZip, region, country, edades)
        elif menu == '3':
            usuarios_brasil(nombres, telefonos, mails, country)
        elif menu == '4':
            usuarios_mas_jovenes(nombres, telefonos, mails, address, postalZip, region, country, edades)
        elif menu == '5':
            promedio_edades(edades)
        elif menu == '6':
            brasil_mayor_edad(nombres, telefonos, mails, address, postalZip, region, country, edades)
        elif menu == '7':
            mexico_brasil_postal(nombres, telefonos, mails, address, postalZip, region, country, edades)
        elif menu == '8':
            italianos_mayores_40(nombres, telefonos, mails, country, edades)
        elif menu == '9':
            mexico_ordenado(nombres, telefonos, mails, address, postalZip, region, country, edades)
        elif menu == '10':
            jovenes_ordenados(nombres, telefonos, mails, address, postalZip, region, country, edades)
        else:
            mexico_brasil_ordenado(nombres, telefonos, mails, address, postalZip, region, country, edades)
        
        menu = menu_opciones()





opciones()