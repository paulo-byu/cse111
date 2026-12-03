# Desafio Adicional: Criado código para colocar a quantidade de dias
# que faltam para a promoção de ano novo.

import csv
import sys
from datetime import datetime


def ler_dicionario(nome_arquivo, indice_coluna_chave):
    """
    Parâmetros: filename, indice_coluna_chave
    Tipo de Retorno: Dicionário
    A função retorna um dicionário de produtos.
    """
    dicionario = {}
    try:
        with open(nome_arquivo, "rt", encoding="utf-8") as arquivo_csv:
            leitor = csv.reader(arquivo_csv)
            next(leitor)

            for linha in leitor:
                chave = linha[indice_coluna_chave]

                dicionario[chave] = linha
    except FileNotFoundError as err_nao_encontrado:
        print(err_nao_encontrado)
        print("Não foi possível carregar os produtos. Programa encerrado.")
        sys.exit(1)

    return dicionario

def main():
    """
    Parâmetros: Nenhum
    Retorno: Nenhum
    Lê o arquivo recibo.csv, processa esse arquivo e exibe o recibo de acordo com os requisitos.
    """
    INDICE_ID = 0
    INDICE_NOME = 1
    INDICE_PRECO = 2
    INDICE_QUANTIDADE = 1
    dic_produtos = ler_dicionario("produtos.csv", INDICE_ID)
   

    with open("pedido.csv", "rt", encoding="utf-8") as arquivo_csv:
        leitor = csv.reader(arquivo_csv)
        next(leitor)


        print("Mercado São Luiz")
        subtotal = 0
        numero_de_produtos = 0
        
        for linha in leitor:
            try:
                id_produto = linha[INDICE_ID]
                produto = dic_produtos[id_produto]
                nome_produto = produto[INDICE_NOME]
                preco_produto = float(produto[INDICE_PRECO])
                quantidade_produto = int(linha[INDICE_QUANTIDADE])
                subtotal += quantidade_produto * preco_produto
                numero_de_produtos += quantidade_produto
            except KeyError as erro_chave:
                print(f"Produto *** {erro_chave} *** não encontrado")
                continue
            print(f"{nome_produto}: {quantidade_produto} @ {preco_produto}")
        print(f"Número de itens: {numero_de_produtos}")
        print(f"Subtotal: {subtotal:.2f}")
        imposto = 0.06 * subtotal
        print(f"Imposto sobre vendas: {imposto:.2f}")
        total = subtotal + imposto
        print(f"Total: {total:.2f}")
        print("Obrigado por comprar no Mercado São Luiz.")
        data_e_hora_atuais = datetime.now()
        data_pura = data_e_hora_atuais.date()
        data = data_pura.strftime("%d/%m/%Y")
        hora_pura = data_e_hora_atuais.time().replace(microsecond=0)
        print(f"{data} {hora_pura}")

        dia_ano_novo = datetime(data_pura.year + 1, 1, 1).date()
        dias_promocao = (dia_ano_novo - data_pura).days
        print("*** Atenção ***")
        print(f"Faltam {dias_promocao} dias para a promoção de Ano Novo.")

if __name__ == "__main__":
    main()