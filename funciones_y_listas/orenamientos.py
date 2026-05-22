def ordenar_nombres(nombres, edades):

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            if nombres[i] > nombres[j]:

                aux = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux

                aux = edades[i]
                edades[i] = edades[j]
                edades[j] = aux


nombres = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]

edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]

ordenar_nombres(nombres, edades)

print(nombres)
print(edades)


def ordenar_materias(nombres, puntos):

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            if nombres[i] > nombres[j]:

                aux = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux

                aux = puntos[i]
                puntos[i] = puntos[j]
                puntos[j] = aux

            elif nombres[i] == nombres[j]:

                if puntos[i] < puntos[j]:

                    aux = puntos[i]
                    puntos[i] = puntos[j]
                    puntos[j] = aux


nombres = ["Matematica","Investigacion Operativa","Ingles","Literatura","Ciencias Sociales","Computacion","Ingles","Algebra","Contabilidad","Artistica", "Algoritmos","Base de Datos", "Ergonomia", "Naturaleza"]

puntos = [100,98,56,25,87,38,64,42,28,91,66,35,49,57]

ordenar_materias(nombres, puntos)

print(nombres)
print(puntos)


def ordenar_estudiantes(estudiantes, apellidos, notas):

    for i in range(len(estudiantes)-1):

        for j in range(i+1, len(estudiantes)):

            if apellidos[i] > apellidos[j]:

                aux = apellidos[i]
                apellidos[i] = apellidos[j]
                apellidos[j] = aux

                aux = estudiantes[i]
                estudiantes[i] = estudiantes[j]
                estudiantes[j] = aux

                aux = notas[i]
                notas[i] = notas[j]
                notas[j] = aux

            elif apellidos[i] == apellidos[j]:

                if estudiantes[i] > estudiantes[j]:

                    aux = estudiantes[i]
                    estudiantes[i] = estudiantes[j]
                    estudiantes[j] = aux

                    aux = notas[i]
                    notas[i] = notas[j]
                    notas[j] = aux

                elif estudiantes[i] == estudiantes[j]:

                    if notas[i] < notas[j]:

                        aux = notas[i]
                        notas[i] = notas[j]
                        notas[j] = aux


estudiantes = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Maria","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Maria"]

apellidos = ["Sosa","Gutierrez","Alsina","Martinez","Sosa","Ramirez","Perez","Lopez","Arregui","Mitre","Andrade","Loza","Antares","Roca","Perez"]

notas = [8,4,9,10,8,6,4,8,7,5,6,7,10,4,8]

ordenar_estudiantes(estudiantes, apellidos, notas)

print(estudiantes)
print(apellidos)
print(notas)

