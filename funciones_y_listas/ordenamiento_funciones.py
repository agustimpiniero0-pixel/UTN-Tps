def mexico_ordenado(nombres, telefonos, mails, address, postalZip, region, country, edades):

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            if country[i] == 'Mexico' and country[j] == 'Mexico':

                if nombres[i] > nombres[j]:

                    aux = nombres[i]
                    nombres[i] = nombres[j]
                    nombres[j] = aux

                    aux = telefonos[i]
                    telefonos[i] = telefonos[j]
                    telefonos[j] = aux

                    aux = mails[i]
                    mails[i] = mails[j]
                    mails[j] = aux

                    aux = address[i]
                    address[i] = address[j]
                    address[j] = aux

                    aux = postalZip[i]
                    postalZip[i] = postalZip[j]
                    postalZip[j] = aux

                    aux = region[i]
                    region[i] = region[j]
                    region[j] = aux

                    aux = country[i]
                    country[i] = country[j]
                    country[j] = aux

                    aux = edades[i]
                    edades[i] = edades[j]
                    edades[j] = aux

    for i in range(len(nombres)):

        if country[i] == 'Mexico':

            print('----------------------')
            print(nombres[i], edades[i], mails[i])
            print('----------------------')



def jovenes_ordenados(nombres, telefonos, mails, address, postalZip, region, country, edades):

    menor = edades[0]

    for edad in edades:

        if edad < menor:
            menor = edad

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            if edades[i] > edades[j]:

                aux = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux

                aux = telefonos[i]
                telefonos[i] = telefonos[j]
                telefonos[j] = aux

                aux = mails[i]
                mails[i] = mails[j]
                mails[j] = aux

                aux = address[i]
                address[i] = address[j]
                address[j] = aux

                aux = postalZip[i]
                postalZip[i] = postalZip[j]
                postalZip[j] = aux

                aux = region[i]
                region[i] = region[j]
                region[j] = aux

                aux = country[i]
                country[i] = country[j]
                country[j] = aux

                aux = edades[i]
                edades[i] = edades[j]
                edades[j] = aux

            elif edades[i] == edades[j]:

                if nombres[i] > nombres[j]:

                    aux = nombres[i]
                    nombres[i] = nombres[j]
                    nombres[j] = aux

    for i in range(len(nombres)):

        if edades[i] == menor:

            print('----------------------')
            print(nombres[i], edades[i], mails[i])
            print('----------------------')



def mexico_brasil_ordenado(nombres, telefonos, mails, address, postalZip, region, country, edades):

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            condicion_i = (country[i] == 'Mexico' or country[i] == 'Brazil') and postalZip[i] > 8000

            condicion_j = (country[j] == 'Mexico' or country[j] == 'Brazil') and postalZip[j] > 8000

            if condicion_i and condicion_j:

                if nombres[i] < nombres[j]:

                    aux = nombres[i]
                    nombres[i] = nombres[j]
                    nombres[j] = aux

                    aux = telefonos[i]
                    telefonos[i] = telefonos[j]
                    telefonos[j] = aux

                    aux = mails[i]
                    mails[i] = mails[j]
                    mails[j] = aux

                    aux = address[i]
                    address[i] = address[j]
                    address[j] = aux

                    aux = postalZip[i]
                    postalZip[i] = postalZip[j]
                    postalZip[j] = aux

                    aux = region[i]
                    region[i] = region[j]
                    region[j] = aux

                    aux = country[i]
                    country[i] = country[j]
                    country[j] = aux

                    aux = edades[i]
                    edades[i] = edades[j]
                    edades[j] = aux

                elif nombres[i] == nombres[j]:

                    if edades[i] < edades[j]:

                        aux = edades[i]
                        edades[i] = edades[j]
                        edades[j] = aux

    for i in range(len(nombres)):

        if (country[i] == 'Mexico' or country[i] == 'Brazil') and postalZip[i] > 8000:

            print('----------------------')
            print(nombres[i], edades[i], postalZip[i], country[i])
            print('----------------------')



