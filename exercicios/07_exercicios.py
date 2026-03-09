# Escreva um programa que receba uma lista de números do usuário e 
# conte quantas vezes um número específico aparece na lista.
# Solicite ao usuário um número e exiba a contagem.

# %%
lista = [1, 2, 3, 4, 5, 6, 4, 9, 7, 8, 1, 3, 4, 5, 2, 3, 4, 5, 5, 5, 6, 9]

contador = 0
numero = input("Entre com um numero: ")
numero = int(numero)

for i in lista:
    if i == numero:
        contador += 1
print("Total de numeros na lista : ", contador)

# %%
