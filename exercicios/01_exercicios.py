# %%
# 1. Faça um programa que de bom dia.
print("Bom dia")
# %%
#Faça um programa que de bom dia, pergunta o nome da pessoa 
# e responde que é um prazer conhecer ela, citando o nome da pessoa.

print("Bom dia.")

nome = input("Qual o seu nome?")

print("É um prazer te conhecer", nome)

# %%
#Crie uma história simples. Adicione essa história em um programa. 
# A cada parágrafo, a história deve aguardar o usuário apertar “enter” para 
# dar continuidade.

p1 = ("Era uma vez uma pessoa muito legal, que gostava de passear.")
p2 = ("Quando estava passeado ele viu varias pessoas diferentes.")
p3 = ("Decidiu parar para conversar com uma pessoa para saber mais sobre ela")

input(p1)
input(p2)
input(p3)

#%%
#Faça um programa que receba um número inteiro e
#calcule sua raiz quadrada e exiba o resultado.

numero = input("Digite um numero inteiro")
numero = int(numero)
raiz = numero ** 0.5 #Igual a (1/2)

print("Raiz quadrada de", numero, "é", raiz)

#%%
#Faça um programa que exiba o dobro de um número inserido pelo usuário.

numero = input("Digite um numero para encontrar a dobro: ")

numero = int(numero)

dobro = numero * 2 
print("O dobro de:", numero, "é:", dobro)
# %%
