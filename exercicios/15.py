import json

texto = '''{
    "loja": "TechPoint",
    "situacao": {"bairro": "Centro", "aberta": true},
    "celulares": [
        {"modelo": "Galaxy A55", "preco": 1800, "estoque": 4},
        {"modelo": "Moto G84", "preco": 1300, "estoque": 0},
        {"modelo": "iPhone 15", "preco": 4500, "estoque": 2}
    ]
}'''

dados = json.loads(texto)

print(f'{dados["loja"]} - {dados["situacao"]['bairro']}')
if dados["situacao"]["aberta"]:
    print('A loja está aberta.')
else:
    print('A loja está fechada')

mais_barato = dados["celulares"][2]

for modelo in dados["celulares"]:
    if modelo["estoque"] == 0:
        print(f'{modelo["modelo"]}: R$ {modelo["preco"]} (esgotado)')
    else:
        print(f'{modelo["modelo"]}: R$ {modelo["preco"]}')

    if modelo["preco"] < mais_barato["preco"]:
        mais_barato = modelo

print(f'Mais barato: {mais_barato["modelo"]} (R$ {mais_barato["preco"]})')


# TechPoint - Centro
# A loja está aberta
# Galaxy A55: R$ 1800
# Moto G84: R$ 1300 (esgotado)
# iPhone 15: R$ 4500
# Mais barato: Moto G84 (R$ 1300)