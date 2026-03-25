letras = ['a', 'z', 'a', 'c', 'a', 'b', 'd', 'b', 'b']
vistos = set()
repetidos = set()

for n in letras:
    if n in vistos:
        repetidos.add(n)
    else:
        vistos.add(n)

resultado = []
for n in letras:
    if n not in repetidos:
        resultado.append(n)
print(resultado)


