letras = ['a', 'z', 'a', 'c', 'a', 'b', 'd', 'b', 'b']

conteo = {}
for c in letras:
    conteo[c] = conteo.get(c, 0) + 1
no_repetidos = [c for c in letras if conteo[c] == 1]

print(no_repetidos)



