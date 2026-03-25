def ordenar_palabras(lista):
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if lista[j] > (lista[j + 1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


# Ejemplo de uso
palabras = ["perro", "zorro", "gato", "tucan"]
ordenados = ordenar_palabras(palabras.copy())

print("Lista original:", palabras)
print("Lista ordenada:", ordenados)
