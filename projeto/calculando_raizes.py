import math


def recebe_parametros():
    print("Insira os  coeficientes da Equação de 2o Grau: ")    
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))
    return a, b, c

def calcula_delta(a, b, c):
    delta = b ** 2 - 4 * a * c
    return delta

def verifica_quantidade_raizes(delta):
    if delta > 0:
        return "A Equação tem 2 raízes reais diferentes."
    elif delta == 0:
        return "A Equação tem uma raiz real ou uma raiz dupla."
    else:
        return "A Equação não tem raízes reais."

def calcula_vertice(delta, a, b):
    x_vertice = (-1 *  b) / (2 * a)
    y_vertice = (-1 * delta) / (4 * a)
    return x_vertice, y_vertice

def calcula_raizes(delta, a, b):
    raiz_a = ((-1) * b + math.sqrt(delta)) / (2 * a)
    raiz_b = ((-1) * b - math.sqrt(delta)) / (2 * a)
    return raiz_a, raiz_b

def main():
    print("*** Calcula Raízes ***")
    a, b, c = recebe_parametros()
    delta = calcula_delta(a, b, c)
    print(verifica_quantidade_raizes(delta))
    x_vertice, y_vertice = calcula_vertice(delta, a, b)
    print(f"V({x_vertice:.2f}, {y_vertice:.2f})")
    raiz_a, raiz_b = calcula_raizes(delta, a, b)
    print(f"x1 = {raiz_a:.2f} e x2 = {raiz_b:.2f}")


if __name__ == "__main__":
    main()


