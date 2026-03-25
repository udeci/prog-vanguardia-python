def dividir(a, b):
    try:
        if a % b == 0:
            resultado = a // b
            print(f"Resultado: {resultado}")
    except ZeroDivisionError:
        print("Error: División por cero detectada.")


def main1():
    dividir(0, 5)
    dividir(5, 10)
    dividir(10, 0)

if __name__ == "__main__":
    main1()