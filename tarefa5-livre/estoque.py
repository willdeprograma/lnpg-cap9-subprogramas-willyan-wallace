def cadastrar_produto():
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço: "))
    return {"nome": nome, "quantidade": quantidade, "preco": preco}


def mostrar_produto(produto):
    print("Produto:", produto["nome"])
    print("Quantidade:", produto["quantidade"])
    print("Preço:", produto["preco"])


def calcular_valor_total(produto):
    return produto["quantidade"] * produto["preco"]


def aplicar_desconto(produto):
    produto["preco"] = produto["preco"] * 0.9


def atualizar_quantidade(produto, nova_qtd):
    produto["quantidade"] = nova_qtd


def menu():
    print("\n1 - Cadastrar produto")
    print("2 - Mostrar produto")
    print("3 - Valor total")
    print("4 - Aplicar desconto")
    print("5 - Sair")


produto = None

while True:

    menu()

    opcao = input("Escolha: ")

    if opcao == "1":
        produto = cadastrar_produto()

    elif opcao == "2":
        if produto:
            mostrar_produto(produto)

    elif opcao == "3":
        if produto:
            print("Valor total:", calcular_valor_total(produto))

    elif opcao == "4":
        if produto:
            aplicar_desconto(produto)

    elif opcao == "5":
        break
