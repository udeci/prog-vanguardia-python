def ordenar_por_burbuja(datos):
    n = len(datos)
    i = 0

    while i < (n - 1):
        for j in range(n - 1 - i):
            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]
        i += 1


lista = [5, 2, 9, 1, 3]
ordenar_por_burbuja(lista)
print(lista)  # [1, 2, 3, 5, 9]
