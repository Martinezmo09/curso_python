# %%
#Faça um programa que vende uma garrafa de água:
#Se o cliente escolher água mineral natural, será cobrado R$1,50
#Se o cliente escolher água mineral com gás, será cobrado R$2,50

texto = """
Escolha uma água para comprar,
(1) Agua natural
(2) Agua natural com gás
"""

opcao = input(texto)
if opcao == "1":
    print("Valor da água natural é R$1,50")

elif opcao == "2":
    print("Valor da água natural com gás é R$2,50")

else:
    print("Entre com as opções corretas, por favor")
# %%
# Altere o programa anterior para considerar a quantidade de garrafas de água

texto = """
Escolha uma água para comprar,
(1) Agua natural R$ 1.50
(2) Agua natural com gás R$ 2.50
"""

opcao = input(texto)

valor_item = 0
if opcao == "1":
    valor_item = 1.5
elif opcao == "2":
    valor_item = 2.5
if valor_item == 0:
    print("Entre com as opções corretas, por favor.")
else:
    qtde = input("Quantas garrafas ?")
    qtde = int(qtde)
    valor_total = valor_item * qtde
    print("Sua conta deu R$", valor_total)

# %%
