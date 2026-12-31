import json

with open('exercicios/23.json', 'r', encoding="utf-8") as arquivo:
    votos = json.load(arquivo)


def urna():
    votacao = {
        'pizza': 0, 
        'sushi': 0, 
        'hamburguer': 0, 
        'lasanha': 0
        }
    max = 0
    vencedor = ''
    conjunto = {}
    for voto in votos:
        if voto == "Pizza":
            votacao['pizza'] += 1
        elif voto == "Sushi":
            votacao['sushi'] += 1
        elif voto == "Hambúrguer":
            votacao['hamburguer'] += 1
        elif voto == "Lasanha":
            votacao['lasanha'] += 1
    for voto in votacao:
        if votacao[voto] > max:
            max = votacao[voto]
            vencedor = voto
        else:
            pass

    conjunto = {vencedor: max}
    
    return f'Vencedor: {vencedor}\nPontuação:{max}'

print(urna())
   
#["Pizza", "Sushi", "Pizza", "Hambúrguer", "Sushi", "Pizza", "Lasanha"]
# {'pizza': 3, 'sushi': 2, 'hamburguer': 1, 'lasanha': 1}