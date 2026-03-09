# %%
#Faça o programa de uma sorveteria, onde o usuário pode escolher:
#Tipo de sorvete: casquinha (R$1,00), cascão (R$2,50), cestinha (R$4,00)
#Sabor do sorvete: morango, creme, chocolate
#Cobertura: Caramelo (R$1,50), morango (R$1,50), chocolate (R$1,50), sem cobertura (R$0,00)

texto = """
Qual tipo de sorvete você quer?
(1) Casquinha R$ 1,00
(2) Cascão R$ 2,50
(3) Cestinha R$ 4,00
"""
sabor ="""
Qual o saber do sorvete?
(4) Morango
(5) Creme
(6) Chocolate
"""

cobertura = """
Qual cobertura você quer?
(7) Caramelo R$ 1,50
(8) Morango R$ 1,50
(9) Chocolate R$ 1,50
(10) Sem cobertura R$ 0
"""

opcao = input (texto)
valor_item = 0
valor = 1.5
if opcao == "1":
    valor_item = 1
    
elif opcao == "2":
    valor_item = 2.5

elif opcao == "3":
    valor_item = 4

if valor_item == 0:
     ("Entre com uma opção valida.")
else: 
    input(sabor)
    input(cobertura)
    valor = int(valor)
    valor_total = valor_item + valor
    print("Sua conta deu R$",  valor_total)

# %%
