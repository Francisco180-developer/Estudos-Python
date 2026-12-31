# ============================================================
# JOGO DOS DADOS (versão site do exercicios/24.py)
#
# Como rodar:  python jogo-dos-dados/app.py
# Depois abra: http://127.0.0.1:5000
# Para parar:  Ctrl + C no terminal
# ============================================================

import json
import os
import random

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Pasta onde este app.py está. Assim os arquivos são achados
# não importa em que pasta o terminal esteja aberto.
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_JOGADORES = os.path.join(PASTA, 'jogadores.json')
ARQUIVO_BANCO = os.path.join(PASTA, 'banco.json')

PERGUNTAS_POR_RODADA = 5


# ============================================================
# 1. CARREGAR OS ARQUIVOS (igual ao 24.py)
# ============================================================

try:
    with open(ARQUIVO_JOGADORES, 'r', encoding='utf-8') as arquivo:
        tabela = json.load(arquivo)
except FileNotFoundError:
    tabela = {}

with open(ARQUIVO_BANCO, 'r', encoding='utf-8') as arquivo:
    perguntas = json.load(arquivo)


# ============================================================
# 2. A MEMÓRIA DA RODADA
#
# No terminal, o input() parava o programa e esperava.
# No site, cada clique é um pedido novo, e o Python não lembra
# do anterior. Então guardamos aqui tudo da rodada atual:
# quem joga, os dados, as 5 perguntas e em qual delas estamos.
# ============================================================

partida = {}


# ============================================================
# 3. FUNÇÕES DE APOIO
# ============================================================

def salvar():
    with open(ARQUIVO_JOGADORES, 'w', encoding='utf-8') as arquivo:
        json.dump(tabela, arquivo, ensure_ascii=False, indent=4)


def pegar_pontos(item):
    # item é um par, tipo ('Chico', 20). A posição 1 são os pontos.
    return item[1]


def placar():
    # Lista de pares, de quem tem mais pontos para quem tem menos
    return sorted(tabela.items(), key=pegar_pontos, reverse=True)


def dar_pontos():
    chave = partida['chave']
    tabela[chave] += partida['numero']
    partida['pontos'] += partida['numero']
    partida['situacao'] = 'acertou'
    salvar()


# ============================================================
# 4. PÁGINA INICIAL E JOGADORES (a antiga função nomes)
# ============================================================

@app.route('/')
def inicio():
    return render_template('inicio.html', placar=placar(), aviso='')


@app.route('/adicionar', methods=['POST'])
def adicionar():
    # request.form['nome'] é o "input" do site: pega o que
    # foi digitado no <input name="nome"> do HTML
    nome = request.form['nome'].strip().capitalize()

    if nome == '':
        aviso = 'Digite um nome para entrar no jogo.'
    elif nome in tabela:
        aviso = f'{nome} já está jogando.'
    else:
        tabela[nome] = 0
        salvar()
        return redirect('/')

    return render_template('inicio.html', placar=placar(), aviso=aviso)


# ============================================================
# 5. A RODADA (a antiga função jogo, dividida em páginas)
# ============================================================

@app.route('/sortear', methods=['POST'])
def sortear():
    if tabela == {}:
        return redirect('/')

    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    numero = dado1 + dado2

    partida['chave'] = random.choice(list(tabela.keys()))
    partida['dado1'] = dado1
    partida['dado2'] = dado2
    partida['numero'] = numero
    partida['sorteadas'] = random.sample(perguntas[str(numero)], PERGUNTAS_POR_RODADA)
    partida['posicao'] = 0
    partida['pontos'] = 0
    partida['resposta'] = ''
    partida['situacao'] = 'esperando'     # esperando, acertou ou errou

    return redirect('/dados')


@app.route('/dados')
def dados():
    if partida == {}:
        return redirect('/')
    return render_template('dados.html', partida=partida, total=PERGUNTAS_POR_RODADA)


@app.route('/pergunta')
def pergunta():
    if partida == {}:
        return redirect('/')
    if partida['posicao'] == PERGUNTAS_POR_RODADA:
        return redirect('/fim')
    if partida['situacao'] != 'esperando':
        return redirect('/resultado')

    carta = partida['sorteadas'][partida['posicao']]
    return render_template('pergunta.html', partida=partida, carta=carta, total=PERGUNTAS_POR_RODADA)


@app.route('/responder', methods=['POST'])
def responder():
    # Só corrige se tiver uma pergunta esperando resposta.
    # Sem isso, voltar a página e reenviar daria pontos de novo.
    if partida == {} or partida['situacao'] != 'esperando':
        return redirect('/pergunta')

    carta = partida['sorteadas'][partida['posicao']]
    resposta = request.form['resposta'].strip()
    partida['resposta'] = resposta

    if resposta.lower() != carta['resposta'].lower():
        partida['situacao'] = 'errou'
    else:
        dar_pontos()

    return redirect('/resultado')


@app.route('/corrigir', methods=['POST'])
def corrigir():
    # A sua segunda chance, para quem errou só na digitação
    if partida == {} or partida['situacao'] != 'errou':
        return redirect('/pergunta')

    carta = partida['sorteadas'][partida['posicao']]
    resposta2 = request.form['resposta2'].strip()

    if resposta2.lower() == carta['resposta'].lower():
        partida['resposta'] = resposta2
        dar_pontos()

    return redirect('/resultado')


@app.route('/resultado')
def resultado():
    if partida == {} or partida['situacao'] == 'esperando':
        return redirect('/pergunta')

    carta = partida['sorteadas'][partida['posicao']]
    ultima = partida['posicao'] == PERGUNTAS_POR_RODADA - 1
    return render_template('resultado.html', partida=partida, carta=carta,
                           total=PERGUNTAS_POR_RODADA, ultima=ultima)


@app.route('/proxima', methods=['POST'])
def proxima():
    # Faz o papel do "for": anda uma posição na lista de sorteadas
    if partida == {} or partida['situacao'] == 'esperando':
        return redirect('/pergunta')

    partida['posicao'] += 1
    partida['resposta'] = ''
    partida['situacao'] = 'esperando'

    return redirect('/pergunta')


@app.route('/fim')
def fim():
    if partida == {}:
        return redirect('/')
    if partida['posicao'] < PERGUNTAS_POR_RODADA:
        return redirect('/pergunta')
    return render_template('fim.html', partida=partida, placar=placar())


if __name__ == '__main__':
    app.run(debug=True)
