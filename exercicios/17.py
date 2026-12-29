import json
from urllib.request import urlopen

cidades = {
    "Salvador": {"lat": -12.97, "lon": -38.50},
    "São paulo": {"lat": -23.55, "lon": -46.63},
    "Recife": {"lat": -8.05, "lon": -34.88}
}

def temperatura():
    while True:
        pergunta = input('Informe a cidade na qual deseja saber a temperatura: ').strip().capitalize()
        if pergunta not in cidades:
            print('Digite uma cidade válida')
            continue
        else:
            lat = cidades[pergunta]["lat"]
            lon = cidades[pergunta]["lon"]         

        url = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m'

        break  

    with urlopen(url) as resposta:
        texto = resposta.read().decode('utf-8')

    dados = json.loads(texto)               
    print(f'{pergunta} agora: {dados["current"]["temperature_2m"]} graus')


temperatura()
