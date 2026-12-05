



def main():
    # Cria e exibe uma lista chamada frutas.
    lista_de_frutas = ["pêra", "banana", "maçã", "manga"]
    print(f"original: {lista_de_frutas}")

    # código que inverte a ordem dos elementos da lista
    lista_de_frutas.reverse()
    print(f"invertida: {lista_de_frutas}")

    # código para anexar "laranja" ao final
    lista_de_frutas.append("laranja")
    print(f"anexação de laranja: {lista_de_frutas}")    

    # código para encontrar onde "maçã" está localizado
    # e insira "cereja" antes de "maçã"
    lista_de_frutas.insert(lista_de_frutas.index("maçã"), "cereja")
    print(f"inserção de cereja: {lista_de_frutas}") 

    # código para remover "banana"
    lista_de_frutas.remove("banana")
    print(f"remoção de banana: {lista_de_frutas}") 

    # código para remover o último elemento
    lista_de_frutas.pop()
    print(f"remoção de laranja: {lista_de_frutas}")

    # código para classificar
    lista_de_frutas.sort()
    print(f"ordenada: {lista_de_frutas}")

    # código para limpar,
    lista_de_frutas.clear()
    print(f"vazia: {lista_de_frutas}")

if __name__ == "__main__":
    main()

