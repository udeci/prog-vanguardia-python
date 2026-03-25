numeros = [1, 2, 3, 2, 4, 5, 3, 6]
vistos = set()
repetidos = set()

for n in numeros:
    if n in vistos:
        repetidos.add(n)
    else:
        vistos.add(n)

resultado = []
for n in numeros:
    if n not in repetidos:
        resultado.append(n)
print(resultado)


