def buscar_numero(lista, numero_buscado):

    for numero in lista:

        if numero == numero_buscado:
            return True

    return False

nombres = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises",
            "Sofia","Maria","Pedro","Antonio","Eugenia",
            "Soledad","Mario","Mariela"]

edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]


def buscar_menores(lista_edades):

    menor = lista_edades[0]

    for edad in lista_edades:

        if edad < menor:
            menor = edad

    return menor


