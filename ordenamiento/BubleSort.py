def burbuja(lista):
    n = len(lista)
    for i in range(n - 1):  # Número de pasadas
        for j in range(n - i - 1):  # Comparaciones en cada pasada
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


# Ejemplo de uso
numeros = [5, 1, 4, 2, 8]
ordenados = burbuja(numeros.copy())

print("Lista original:", numeros)
print("Lista ordenada:", ordenados)
