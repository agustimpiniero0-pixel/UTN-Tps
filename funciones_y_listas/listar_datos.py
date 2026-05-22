def usuarios_mexico(nombres, telefonos, mails, address, postalZip, region, country, edades):

    for i in range(len(nombres)):

        if country[i] == 'Mexico':

            print('Nombre:', nombres[i])
            print('Telefono:', telefonos[i])
            print('Mail:', mails[i])
            print('Direccion:', address[i])
            print('Codigo Postal:', postalZip[i])
            print('Region:', region[i])
            print('Pais:', country[i])
            print('Edad:', edades[i])
            print('------------------------')


def usuarios_brasil(nombres, telefonos, mails, country):

    for i in range(len(nombres)):

        if country[i] == 'Brazil':

            print('Nombre:', nombres[i])
            print('Mail:', mails[i])
            print('Telefono:', telefonos[i])
            print('------------------------')


def usuarios_mas_jovenes(nombres, telefonos, mails, address, postalZip, region, country, edades):

    menor_edad = edades[0]

    for edad in edades:

        if edad < menor_edad:
            menor_edad = edad

    for i in range(len(edades)):

        if edades[i] == menor_edad:

            print('Nombre:', nombres[i])
            print('Telefono:', telefonos[i])
            print('Mail:', mails[i])
            print('Direccion:', address[i])
            print('Codigo Postal:', postalZip[i])
            print('Region:', region[i])
            print('Pais:', country[i])
            print('Edad:', edades[i])
            print('------------------------')



def promedio_edades(edades):

    suma = 0

    for edad in edades:

        suma += edad

    promedio = suma / len(edades)

    print('-------------')
    print('Promedio de edad:', promedio)
    print('-------------')



def brasil_mayor_edad(nombres, telefonos, mails, address, postalZip, region, country, edades):

    mayor_edad = 0

    for i in range(len(edades)):

        if country[i] == 'Brazil':

            if edades[i] > mayor_edad:
                mayor_edad = edades[i]

    for i in range(len(edades)):

        if country[i] == 'Brazil' and edades[i] == mayor_edad:

            print('------------------------')
            print('Nombre:', nombres[i])
            print('Telefono:', telefonos[i])
            print('Mail:', mails[i])
            print('Direccion:', address[i])
            print('Codigo Postal:', postalZip[i])
            print('Region:', region[i])
            print('Pais:', country[i])
            print('Edad:', edades[i])
            print('------------------------')




def mexico_brasil_postal(nombres, telefonos, mails, address, postalZip, region, country, edades):

    for i in range(len(nombres)):

        if country[i] == 'Mexico' or country[i] == 'Brazil':

            if postalZip[i] > 8000:

                print('------------------------')
                print('Nombre:', nombres[i])
                print('Telefono:', telefonos[i])
                print('Mail:', mails[i])
                print('Direccion:', address[i])
                print('Codigo Postal:', postalZip[i])
                print('Region:', region[i])
                print('Pais:', country[i])
                print('Edad:', edades[i])
                print('------------------------')




def italianos_mayores_40(nombres, telefonos, mails, country, edades):

    for i in range(len(nombres)):

        if country[i] == 'Italy' and edades[i] > 40:

            print('------------------------')
            print('Nombre:', nombres[i])
            print('Mail:', mails[i])
            print('Telefono:', telefonos[i])
            print('Edad:', edades[i])
            print('------------------------')