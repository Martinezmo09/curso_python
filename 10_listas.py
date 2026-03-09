#%% 

#Uma maneira de definir uma lista
idades = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print (idades)
# %%

lista = ["Matheus", "Martinez", 26, 150.50, False]
print (lista)
# %%

print(lista[1])
# %%

idades = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print (sum(idades)) #Soma das idades

print (len(idades)) #Tamanho da lista

print (sum(idades) / len(idades))
# %%

lista = ["Matheus Martinez", 26, False, "Solteiro",
         ["estagiario", "analista jr", "analista pl", "analista sr"],
         [2000, 3500, 4500, 6500],
         ["Ana", "Maria", "Roberta"]]

print (lista[4][2])
# %%

lista[-1][-1]
# %%

lista[0:5]
# %%
lista[4][1:3]
# %%
lista[4][-2:] #Igual ao exemplo de cima, pegando todos os elementos depois do -2(penultimo)
# %%
lista = ["Matheus Martinez", 26, False, "Solteiro",
         ["estagiario", "analista jr", "analista pl", "analista sr"],
         [2000, 3500, 4500, 6500],
         ["Ana", "Maria", "Roberta"]]

salario = lista[5]
salario[:: -1] #Inverter a lista
# salario [start : stop : step]
# %%
