# Escreva um programa que solicite ao usuário frases. 
# Para parar de solicitar frases, ele pode apenas apertar o “enter”.
#Seu programa deve apresentar cada frase e quantas vezes ela foi repetida.

frases = {}

while True:
    palavra = input("Entre com uma frase: ")
    if palavra == "":
        break
    
    if palavra not in frases:
        frases[palavra] = 1
    else:
        frases[palavra] += 1

for i, j in frases.items():
    print(i, "->", j)

