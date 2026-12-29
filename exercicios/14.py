import json

texto = '''{
    "cidade": "Salvador",
    "atual": {"temperatura": 29.4, "chovendo": false},
    "previsao": [
        {"dia": "Segunda", "min": 23, "max": 30},
        {"dia": "Terça", "min": 22, "max": 28},
        {"dia": "Quarta", "min": 24, "max": 31}
    ]
}'''

dados = json.loads(texto)          # texto -> dicionário

print(f'{dados["cidade"]}: {dados["atual"]["temperatura"]} graus')

if dados["atual"]["chovendo"]:
    print('Está chovendo')
else:
    print('Não está chovendo')

mais_quente = dados["previsao"][0] #vira {'dia': 'Segunda', 'min': 23, 'max': 30}

for dia in dados["previsao"]:
    print(f'{dia["dia"]}: {dia["min"]} a {dia["max"]}')

    if dia["max"] > mais_quente["max"]:        # achou um mais quente? troca
        mais_quente = dia

print(f'Dia mais quente: {mais_quente["dia"]} ({mais_quente["max"]})')

