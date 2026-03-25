def ordenar_por_intercambio(datos):
    n = len(datos)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if datos[i] > datos[j]:
                datos[i], datos[j] = datos[j], datos[i]


lista = [5, 2, 9, 1, 3]
ordenar_por_intercambio(lista)
print(lista)  # [1, 2, 3, 5, 9]
