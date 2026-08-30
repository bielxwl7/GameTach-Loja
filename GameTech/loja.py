import calculoFrete
print("========== LOJA GAMETECH ==========")
print("Seja bem vindo à GameTech! Aqui você encontra produtos tecnológicos para facilitar seu dia a dia, com qualidade, variedade e ótimos preços. Boas compras!")
print("Faça seu cadastro abaixo.")

print("========== CADASTRO ==========")

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

if idade >= 65:
    desconto = 15
    print(f"Meus parabéns! Temos descontos de {desconto}% para pessoas com mais de 65 anos, aproveite seu desconto {nome}!")
    print("Cadastro realizado!")
elif idade >= 45:
    desconto = 5
    print(f"Meus parabéns! Temos descontos de {desconto}% para pessoas com mais de 45 anos, aproveite seu desconto {nome}!")
    print("Cadastro realizado!")
else:
    desconto = 1
    print("Cadastro realizado!")

print("========== NOSSOS PRODUTOS ==========")
print("1 - Notebook Gamer - R$4.200")
print("2 - Fone Bluetooth - R$600")
print("3 - Monitor 27 Polegadas - R$800")
print("4 - Headset Gamer - R$120")
print("5 - Caixa de Som Mini - R$280")
print("--------------------------------------")

produto = input("Escolha seu produto: ")

if produto == "1":
    periferico = "Notebook Gamer"
    preco = 4200
    print(f"{nome} escolheu o(a) {periferico}. Ótima escolha!")
elif produto == "2":
    periferico = "Fone Bluetooth"
    preco = 600
    print(f"{nome} escolheu o(a) {periferico}. Ótima escolha!")
elif produto == "3":
    periferico = "Monitor 27 Polegadas"
    preco = 800
    print(f"{nome} escolheu o(a) {periferico}. Ótima escolha!")
elif produto == "4":
    periferico = "Headset Gamer"
    preco = 120
    print(f"{nome} escolheu o(a) {periferico}. Ótima escolha!")
elif produto == "5":
    periferico = "Caixa de Som Mini"
    preco = 280
    print(f"{nome} escolheu o(a) {periferico}. Ótima escolha!")
else:
    print("Opção inválida")
    exit()

print("========== CALCULAR FRETE ==========")
print("1 - Resido no Brasil.")
print("2 - Resido fora do Brasil")
localizacao = input("Digite aqui: ")

if localizacao == "1":
    frete = 25
    print("Seu frete custa R$25!")
elif localizacao == "2":
    frete = 150
    print("Seu frete custa R$150")
else:
    print("Opção inválida")
    exit()

print("========== PAGAMENTO ==========")
print("1 - Pix")
print("2 - Cartão de crédito")
print("3 - Cartão de débito")
print("4 - Boleto")

pagamento = input("Escolha: ")

if pagamento == "1":
    desconto += 5
    formabuy = "Pix"
    print(f"Meus parabéns! Temos o adicional de 5% pagando no pix! Aproveite seu desconto {nome}!")
    print(f"{nome} selecionou o {formabuy}.")
elif pagamento == "2":
    formabuy = "Cartão de crédito"
    print(f"{nome} selecionou o {formabuy}.")
elif pagamento == "3":
    formabuy = "Cartão de débito"
    print(f"{nome} selecionou o {formabuy}.")
elif pagamento == "4":
    formabuy = "Boleto"
    print(f"{nome} selecionou o {formabuy}.")
else:
    print("Opção inválida>")
    exit()

total = calculoFrete.calcular_total(preco, frete, desconto)

print("=======================================")
print("              GAME TECH                ")
print("=======================================")
print(" ")
print(f"Cliente: {nome}")
print(f"Produto: {periferico}")
print(f"Preço: R${preco}")
print(f"Desconto: {desconto}%")
print(f"Frete: R${frete}")
print(f"Forma de pagamento: {formabuy}")
print(" ")
print(f"Valor total da compra: R${total}")
print(" ")
print("Obrigado por comprar na GameTech")
print("=======================================")