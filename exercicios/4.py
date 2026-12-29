estoque = {
    "arroz": 10, 
    "feijão": 5
    }

def adicionar(produto, quantidade):
    if produto in estoque:
        estoque[produto] += quantidade
    else:
        estoque[produto] = quantidade

def vender(produto, quantidade):
    if produto not in estoque or quantidade > estoque[produto]:
        return 'Erro na venda'
    else:
        estoque[produto] -= quantidade
        return 'Venda realizada'

print(vender("feijão", 2))   
print(vender("feijão", 50))   
print(vender("leite", 1))     
print(estoque)               