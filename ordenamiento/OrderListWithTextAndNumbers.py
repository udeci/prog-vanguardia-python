def ordenar_lista(lista):
    textos = []
    numeros = []

    for elemento in lista:
        if isinstance(elemento, str):
            textos.append(elemento)
        else:
            numeros.append(elemento)

    for i in range(len(textos)):
        for j in range(len(textos) - 1):
            if textos[j].lower() > textos[j + 1].lower():
                textos[j], textos[j + 1] = textos[j + 1], textos[j]

    for i in range(len(numeros)):
        for j in range(len(numeros) - 1):
            if numeros[j] > numeros[j + 1]:
                numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]

    return textos + numeros


lista = ["zorro", 123, "manzana", "banana", "uva", 78, "limón"]
print(ordenar_lista(lista))
