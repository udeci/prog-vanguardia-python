def sumar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

def calcular(operacion, x, y):
    return operacion(x, y)

print(calcular(sumar, 3, 5))
print(calcular(multiplicar, 3, 5))