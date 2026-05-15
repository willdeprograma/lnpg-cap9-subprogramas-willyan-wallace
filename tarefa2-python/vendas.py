def ler_produto():
    produto = input("Produto: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço unitário: "))
    return produto, quantidade, preco


def calcular_subtotal(qtd, preco):
    return qtd * preco


def calcular_desconto(subtotal):
    if subtotal > 500:
        return subtotal * 0.10
    elif subtotal > 200:
        return subtotal * 0.05
    else:
        return 0


def calcular_total(subtotal, desconto):
    return subtotal - desconto


def imprimir_cupom(produto, subtotal, desconto, total):
    print("\n===== CUPOM =====")
    print("Produto:", produto)
    print("Subtotal:", subtotal)
    print("Desconto:", desconto)
    print("Total:", total)


produto, qtd, preco = ler_produto()

subtotal = calcular_subtotal(qtd, preco)
desconto = calcular_desconto(subtotal)
total = calcular_total(subtotal, desconto)

imprimir_cupom(produto, subtotal, desconto, total)
