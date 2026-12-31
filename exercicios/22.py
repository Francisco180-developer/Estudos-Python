import json
with open('exercicios/22.json', 'r', encoding="utf-8") as arquivo:
    menu = json.load(arquivo)

def gasto():
    total = 0
    for item in menu:
        total += item["valor"]
    return total

def caro():
    max = 0
    for item in menu:
        if item["valor"] > max:
            max = item["valor"]
        else:
            pass
    return max

def categoria():
    comida = 0
    transporte = 0
    lazer = 0
    for item in menu:
        if item["categoria"] == "Comida":
            comida += item["valor"]
        elif item["categoria"] == "Transporte":
            transporte += item["valor"]
        elif item["categoria"] == "Lazer":
            lazer += item["valor"]
    return f'Gasto em comida: {comida}R$\nGasto em lazer: {lazer}R$\nGasto em transporte: {transporte}R$'

print(f'O dinheiro gasto no total foi: {gasto()}R$')
print(f'O maior valor pago foi: {caro()}R$')
print(categoria())


        
        





# [
#     {"descricao": "Lanche", "valor": 25, "categoria": "Comida"},
#     {"descricao": "Uber", "valor": 18, "categoria": "Transporte"},
#     {"descricao": "Pizza", "valor": 60, "categoria": "Comida"},
#     {"descricao": "Cinema", "valor": 32, "categoria": "Lazer"},
#     {"descricao": "Ônibus", "valor": 9, "categoria": "Transporte"}
# ]