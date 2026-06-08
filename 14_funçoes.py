# %% 

def f(x):  
    """definindo "f" como uma função e "x" como os valores dela
    """
    return 1 + x


# %%

f(10)
# %%

def juros_compostos(taxa:float, aporte:int, anos:int)->float:
    """juros_compostos serve para calcular o retorno financeiro apos um aporte, 
calculando sua taxa de juros o tempo (em anos) e o valor do aporte.
    
taxa: um numero flot entre 0 e 1

aporte: um numero inteiro em R$

anos: um numero inteiro > 0
    """
    return aporte * (1 + taxa) ** anos


# %%
juros_compostos(taxa=0.15, aporte=1000, anos=4)
# %%
