#
#
#
#


import math
from datetime import datetime


def recebe_parametros():
    """
    Parâmetros: Nenhum
    Tipo de Retorno: Três números inseridos pelo usuário
    A função retorna os coeficientes de uma equação de 2o grau.
    """
    print("Insira os coeficientes a, b e c de uma Equação de 2o Grau: ") 
    while True:
        try:
            a = float(input("a = "))
            if a == 0:
                print("O coeficiente 'a' deve ser diferente de zero.")
                continue
            b = float(input("b = "))
            c = float(input("c = "))
            return a, b, c
        except ValueError:
            print("Por favor, digite apenas números válidos.")

def calcula_delta(a, b, c):
    """
    Parâmetros: Os coeficientes a, b e c 
    Tipo de Retorno: Um número
    A função retorna o delta de uma equação de 2o grau.
    """
    delta = b ** 2 - 4 * a * c
    return delta

def verifica_quantidade_raizes(delta):
    """
    Parâmetros: O valor do delta
    Tipo de Retorno: Em texto
    A função retorna um texto informando o número de raízes.
    """
    if delta > 0:
        return "A Equação tem 2 raízes reais diferentes."
    elif delta == 0:
        return "A Equação tem uma raiz real ou uma raiz dupla."
    else:
        return "A Equação não tem raízes reais."

def calcula_vertice(delta, a, b):
    """
    Parâmetros: o valor do delta e os coeficientes a e b.
    Tipo de Retorno: Dois números
    A função retorna o vértice do gráfico de uma equação de 2o grau
    """
    x_vertice = -b / (2 * a)
    y_vertice = -delta / (4 * a)
    return x_vertice, y_vertice

def calcula_raizes(delta, a, b):
    """
    Parâmetros: o valor do delta e os coeficientes a e b.
    Tipo de Retorno: Dois números
    A função retorna as raízes de uma equação de 2o grau
    """    
    raiz_a = (-b + math.sqrt(delta)) / (2 * a)
    raiz_b = (-b - math.sqrt(delta)) / (2 * a)
    return raiz_a, raiz_b

def main():
    """
    Parâmetros: Nenhum
    Retorno: Nenhum
    Faz as chamadas das funçõoes e apresenta os resultados do programa.
    """
    print("*** Calcula Raízes ***")
    a, b, c = recebe_parametros()
    delta = calcula_delta(a, b, c)
    print(f"Delta = {delta:.2f}")
    print(verifica_quantidade_raizes(delta))
    x_vertice, y_vertice = calcula_vertice(delta, a, b)
    print(f"V({x_vertice:.2f}, {y_vertice:.2f})")
    if delta >= 0:
        raiz_a, raiz_b = calcula_raizes(delta, a, b)
        print(f"x1 = {raiz_a:.2f} e x2 = {raiz_b:.2f}")
    data_e_hora_atuais = datetime.now()
    data_pura = data_e_hora_atuais.date()
    data = data_pura.strftime("%d/%m/%Y")
    hora_pura = data_e_hora_atuais.time().replace(microsecond=0)
    print(f"{data} {hora_pura}")


if __name__ == "__main__":
    main()


