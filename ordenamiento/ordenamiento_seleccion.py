def ordenar_por_seleccion(datos):
    n = len(datos)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            if datos[j] < datos[menor]:
                menor = j

        if menor != i:
            datos[i], datos[menor] = datos[menor], datos[i]


lista = [5, 2, 9, 1, 3]
ordenar_por_seleccion(lista)
print(lista)  # [1, 2, 3, 5, 9]
