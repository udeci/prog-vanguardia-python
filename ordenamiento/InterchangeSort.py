def intercambio(lista):
    """
    Ordena una lista usando el método de intercambio (Interchange Sort).
    Complejidad: O(n²)
    """
    n = len(lista)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if lista[i] > lista[j]:
                lista[i], lista[j] = lista[j], lista[i]
    return lista


# Ejemplo de uso
numeros = [5, 2, 9, 1, 5, 6]
ordenados = intercambio(numeros.copy())

print("Lista original:", numeros)
print("Lista ordenada:", ordenados)
