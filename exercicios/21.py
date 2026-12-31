import json
try:
    with open('exercicios/21.json', 'r', encoding="utf-8") as arquivo:
        tabela = json.load(arquivo)
except FileNotFoundError:
     tabela = {}

def verificador():


    nome = input('Informe seu nome do seu jogador: ').strip().capitalize()
    
    while True:

        try:
            pontuacao = int(input('Informe sua pontuação obtida: '))
        except ValueError:
            print('Informe uma pontuação válida.')
            continue
        break

    if nome not in tabela:
         tabela[nome] = pontuacao  
    else:
         if pontuacao < tabela[nome]:
              pass
         elif pontuacao == tabela[nome]:
              pass
         else:
              print(f'NOVO RECORDE, PARABENS {nome}')
              tabela[nome] = pontuacao

    with open('exercicios/21.json', 'w', encoding="utf-8") as arquivo:
         json.dump(tabela, arquivo, ensure_ascii=False, indent=4)

verificador()     
    
        
    


    
