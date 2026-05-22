def menu_opciones():

    while True:

        menu = input(
        'Que desea hacer?\n' \
        '0.Cerrar Programa\n'
        '1.Importar listas\n'
        '2.Listar los datos de los usuarios de México\n'
        '3.Listar los nombre, mail y teléfono de los usuarios de Brasil\n'
        '4.Listar los datos del/los usuario/s más joven/es\n'
        '5.Obtener un promedio de edad de los usuarios\n'
        '6.De los usuarios de Brasil, listar los datos del usuario de mayor edad\n'
        '7.Listar los datos de los usuarios de México y Brasil cuyo código postal sea mayor a 8000\n'
        '8.Listar nombre, mail y teléfono de los usuarios italianos mayores a 40 años\n'
        '9.Listar usuarios de México ordenados por nombre\n' \
        '10.Listar usuarios más jóvenes ordenados\n' \
        '11.Listar usuarios de México y Brasil con postal > 8000 ordenados\n'
        'Seleccione el numero: '
        )

        valido = False

        for i in ['0','1','2','3','4','5','6','7','8','9','10','11']:

            if menu == i:
                valido = True
                break

        if valido == True:
            return menu
        print('----------ERROR----------')
        print("Ingrese una opcion valida.")
        print('-------------------------')