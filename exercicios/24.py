import json
import random

with open('exercicios/24-j.json', 'r', encoding='utf-8') as arquivo:
    tabela = json.load(arquivo)

with open('exercicios/24-banco.json', 'r', encoding='utf-8') as arquivo:
    perguntas = json.load(arquivo)




def nomes():

    while True:
    
        nome = input('Digite seu nome de usuário ou digite "Sair" para começar o jogo: ').strip().capitalize()

        if nome == 'Sair':
            break
        elif nome in tabela:
            print(f'O jogador {nome} já está jogando')
            pass
        else:
            tabela[nome] = 0

        with open('exercicios/24-j.json', 'w', encoding='utf-8') as arquivo:
            json.dump(tabela, arquivo, ensure_ascii=False, indent=4)
            
    return tabela

def jogo():

    if tabela == {}:
        nomes()
    
    chave = random.choice(list(tabela.keys()))
    #dado1 = random.randint(1,6)
    #dado2 = random.randint(1,6)
    numero = 1
    lista = perguntas[str(numero)]
    sorteadas = random.sample(lista, 5)

    print(f'Nível de dificuldade das perguntas: {numero}\nJogador da Rodada: {chave}')

    for pergunta in sorteadas:

        print(pergunta["pergunta"])

        resposta = input('Digite a resposta correta: ').strip().lower()

        if resposta != pergunta["resposta"].lower():
            
            resposta2 = input(f'Errado, a reposta certa é {pergunta["resposta"]}, se você tiver cometido algum erro de digitação, digite o nome corretamente para ter seu ponto validadeo, caso realmente tenha errado, é só não responder').strip().lower()
            
            if resposta2 == pergunta["resposta"].lower():
                tabela[chave] += numero

            elif resposta2 == '':
                pass

        else:
            print('Respota correta')
            tabela[chave] += numero

    print(f'{chave} fez {tabela[chave]} pontos')

    with open('exercicios/24-j.json', 'w', encoding='utf-8') as arquivo:
        json.dump(tabela, arquivo, ensure_ascii=False, indent=4)
        
jogo()


                


















