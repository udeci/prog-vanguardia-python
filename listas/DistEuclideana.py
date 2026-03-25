import math


def calcular_distancias(punto_ref, puntos):
    """
    Calcula las distancias euclidianas desde un punto de referencia
    a cada punto del conjunto.

    :param punto_ref: Tupla (x, y) del punto de referencia.
    :param puntos: Lista de tuplas [(x1, y1), (x2, y2), ...].
    :return: Lista de distancias.
    """
    x_ref, y_ref = punto_ref
    distancias = []

    for (x, y) in puntos:
        distancia = math.sqrt((x - x_ref) ** 2 + (y - y_ref) ** 2)
        distancias.append(distancia)

    return distancias


# Ejemplo de uso
punto_referencia = (2, 3)
conjunto_puntos = [(4, 5), (1, 1), (3, 7), (0, 0)]

resultado = calcular_distancias(punto_referencia, conjunto_puntos)
print("Distancias euclidianas:", resultado)
