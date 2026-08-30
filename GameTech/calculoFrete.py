def calcular_total(preco, frete, desconto):
    valor_desconto = preco * desconto / 100
    preco_com_desconto = preco - valor_desconto
    total = preco_com_desconto + frete

    return total