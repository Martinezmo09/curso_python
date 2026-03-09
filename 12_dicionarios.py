#Dicionarios são pares de chave/valor
#Dicionários são pares chave/valor. As chaves podem ser strings ou inteiros, 
# e os valores podem ser de qualquer tipo, uma vez que também são apontamentos para objetos em memória.

# %%
dados_mat = {
    "nome":"Matheus",
    "Sobrenome":"Martinez",
    "Filhos":False,
    "Remuneração":[1200, 3500, 5500, 7500],
    "Cargos":[
        {"nome": "estagiario", "empresa": "avon"},
        {"nome": "analista jr", "empresa": "natura"},
        {"nome": "analista pl", "empresa": "oboticario"},
        {"nome": "analista sr", "empresa": "marykay"},         
    ]
}

print(dados_mat["Cargos"][-1]["empresa"])

# %%

dados_mat["estado civil"] = "Solteiro"

# %%
print (dados_mat)

# %%

print("Chaves: ", dados_mat.keys())
print("Valores: ", dados_mat.values())
print("Itens: ", dados_mat.items())
# %%

for i in dados_mat:
    print(i, "->", dados_mat[i])
# %%

for chave, valor in dados_mat.items():
    print(chave, "->", valor)
# %%
