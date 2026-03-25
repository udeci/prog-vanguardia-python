def burbuja_optimizado(lista):
    """
    Ordena una lista usando el método de burbujeo optimizado (Bubble Sort).
    Complejidad:
        - Peor caso: O(n²)
        - Mejor caso (lista ya ordenada): O(n)
    """
    n = len(lista)
    for i in range(n - 1):
        intercambio = False  # Bandera para detectar si hubo algún intercambio
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                # Intercambiar los elementos adyacentes
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambio = True
        # Si no hubo ningún intercambio en una pasada, la lista ya está ordenada
        if not intercambio:
            break
    return lista


# Ejemplo de uso
numeros = [5, 1, 4, 2, 8]
ordenados = burbuja_optimizado(numeros.copy())

print("Lista original:", numeros)
print("Lista ordenada:", ordenados)
