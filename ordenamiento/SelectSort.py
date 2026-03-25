def seleccion(lista):
    """
    Ordena una lista usando el método de selección (Selection Sort).
    Complejidad: O(n²)
    """
    n = len(lista)
    for i in range(n - 1):
        # Suponemos que el elemento actual es el mínimo
        min_index = i
        # Buscamos el elemento más pequeño en el resto de la lista
        for j in range(i + 1, n):
            if lista[j] < lista[min_index]:
                min_index = j
        # Intercambiamos si encontramos un elemento menor
        if min_index != i:
            lista[i], lista[min_index] = lista[min_index], lista[i]
    return lista


# Ejemplo de uso
numeros = [64, 25, 12, 22, 11]
ordenados = seleccion(numeros.copy())

print("Lista original:", numeros)
print("Lista ordenada:", ordenados)
