# ============================================================
# JSON EM PYTHON
# ============================================================
#
# JSON é um formato de TEXTO para guardar e trocar dados.
#
# Ele se parece muito com os dicionários e listas do Python,
# mas é usado por praticamente todas as linguagens.
#
# Usamos JSON para:
#
# - Salvar dados em um arquivo e recuperá-los depois.
# - Receber dados de sites e APIs.
#
# Ideia principal:
#
# Python -> JSON : dump  (arquivo) ou dumps (texto)
# JSON -> Python : load  (arquivo) ou loads (texto)
#
# Os exemplos abaixo podem ser executados em sequência.
# Eles criam um arquivo de exemplo, apagado no final.


import json
import os


ARQUIVO = 'exemplo-anotacao.json'


# ============================================================
# 1. COMO É UM JSON
# ============================================================
#
# Um JSON pode conter:
#
# - Objetos {}, que viram dicionários.
# - Listas [].
# - Textos, sempre entre aspas DUPLAS.
# - Números, true, false e null.
#
# Diferenças de escrita entre os dois:
#
# Python          JSON
# True            true
# False           false
# None            null
# 'texto'         "texto"
#
# A conversão troca esses valores automaticamente.


# ============================================================
# 2. DUMPS — PYTHON PARA TEXTO
# ============================================================
#
# dumps() recebe um dicionário ou uma lista
# e retorna um TEXTO em formato JSON.
#
# O s do final vem de string.


jogador = {
    'nome': 'Ana',
    'nivel': 3,
    'vivo': True,
    'arma': None
}

texto = json.dumps(jogador)

print(texto)
print(type(texto))

# Resultado esperado:
# {"nome": "Ana", "nivel": 3, "vivo": true, "arma": null}
# <class 'str'>


# ============================================================
# 3. LOADS — TEXTO PARA PYTHON
# ============================================================
#
# loads() faz o caminho contrário: recebe um texto JSON
# e retorna o dicionário ou a lista.
#
# As três aspas permitem um texto com várias linhas.


texto = '''{
    "nome": "Ana",
    "vivo": true
}'''

dados = json.loads(texto)

print(dados)
print(type(dados))
print(dados['nome'])

# Resultado esperado:
# {'nome': 'Ana', 'vivo': True}
# <class 'dict'>
# Ana


# Antes do loads, o conteúdo é apenas um texto.
# Usar texto['nome'] causaria TypeError.
#
# loads() não altera o texto original. Ele RETORNA os dados,
# por isso precisamos guardá-los em uma variável.


# ============================================================
# 4. DUMP — SALVAR EM UM ARQUIVO
# ============================================================
#
# dump(dados, arquivo) escreve os dados em um arquivo aberto.
#
# 1º argumento: O QUE salvar.
# 2º argumento: ONDE salvar, a variável criada pelo as.
#
# dump() apenas escreve. Ele retorna None.


compras = {'Leite': 2, 'Pão': 5}

with open(ARQUIVO, 'w', encoding='utf-8') as arquivo:
    json.dump(compras, arquivo, ensure_ascii=False, indent=4)

print('Arquivo salvo.')

# Resultado esperado:
# Arquivo salvo.
#
# Conteúdo do arquivo:
# {
#     "Leite": 2,
#     "Pão": 5
# }


# ============================================================
# 5. LOAD — LER DE UM ARQUIVO
# ============================================================
#
# load(arquivo) lê o arquivo e RETORNA os dados.


with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
    compras = json.load(arquivo)

print(compras)
print(compras['Leite'])

# Resultado esperado:
# {'Leite': 2, 'Pão': 5}
# 2


# ============================================================
# 6. RESUMO DAS QUATRO FUNÇÕES
# ============================================================
#
# Função     Direção             Usa        Retorna
# dump       Python -> JSON      arquivo    None
# dumps      Python -> JSON      texto      o texto
# load       JSON -> Python      arquivo    os dados
# loads      JSON -> Python      texto      os dados
#
# Macetes:
#
# - load = carregar. dump = despejar.
# - Com s no final, trabalha com string.


# ============================================================
# 7. ENSURE_ASCII E INDENT
# ============================================================
#
# São opcionais e só mudam a aparência do JSON.
#
# ensure_ascii=False mantém os acentos.
# indent=4 organiza em linhas, com 4 espaços de recuo.


item = {'nome': 'poção'}

print(json.dumps(item))
print(json.dumps(item, ensure_ascii=False))
print(json.dumps(item, ensure_ascii=False, indent=4))

# Resultado esperado:
# {"nome": "po\u00e7\u00e3o"}
# {"nome": "poção"}
# {
#     "nome": "poção"
# }


# ============================================================
# 8. ALTERAR UM JSON: LER, ALTERAR, SALVAR
# ============================================================
#
# Não editamos o arquivo diretamente. O ciclo é sempre:
#
# 1. Ler o arquivo para o Python.
# 2. Alterar o dicionário ou a lista.
# 3. Salvar tudo de volta.


with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
    compras = json.load(arquivo)

compras['Leite'] += 3
compras['Arroz'] = 1

with open(ARQUIVO, 'w', encoding='utf-8') as arquivo:
    json.dump(compras, arquivo, ensure_ascii=False, indent=4)

print(compras)

# Resultado esperado:
# {'Leite': 5, 'Pão': 5, 'Arroz': 1}


# Use 'w', que substitui o conteúdo inteiro.
#
# Com 'a', o segundo JSON ficaria depois do primeiro,
# e o arquivo deixaria de ser um JSON válido:
#
# {"Leite": 2}{"Leite": 5}
#
# Atenção: 'w' apaga o arquivo assim que ele é aberto.
# Se o dump falhar depois disso, o conteúdo antigo se perde.


# ============================================================
# 9. QUANDO O ARQUIVO AINDA NÃO EXISTE
# ============================================================
#
# Na primeira execução do programa, o arquivo não existe,
# e open() com 'r' causa FileNotFoundError.
#
# Tratamos o erro começando com um dicionário vazio.


def carregar(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return {}


print(carregar('arquivo-que-nao-existe.json'))

# Resultado esperado:
# {}


# ============================================================
# 10. QUANDO O JSON É INVÁLIDO
# ============================================================
#
# Um arquivo em branco ou com erro de escrita causa
# json.JSONDecodeError.
#
# Causas comuns:
#
# - Arquivo vazio. O correto seria conter pelo menos {} ou [].
# - Aspas simples no lugar de aspas duplas.
# - True no lugar de true.
# - Vírgula sobrando depois do último item.


for exemplo in ['{}', '', "{'nome': 'Ana'}", '{"vivo": True}']:
    try:
        print('Válido:', json.loads(exemplo))
    except json.JSONDecodeError:
        print('JSON inválido')

# Resultado esperado:
# Válido: {}
# JSON inválido
# JSON inválido
# JSON inválido


# ============================================================
# 11. DADOS ANINHADOS
# ============================================================
#
# É comum um JSON ter dicionários e listas dentro de outros.
#
# Para cada parte, pergunte:
#
# - É um dicionário {}? Acesse pela chave.
# - É uma lista []? Percorra com for ou use um índice.
#
# Lemos o caminho de fora para dentro.


texto = '''{
    "loja": "TechPoint",
    "situacao": {"bairro": "Centro", "aberta": true},
    "celulares": [
        {"modelo": "Galaxy A55", "preco": 1800},
        {"modelo": "Moto G84", "preco": 1300}
    ]
}'''

dados = json.loads(texto)

print(dados['loja'])
print(dados['situacao']['bairro'])
print(dados['celulares'][0]['modelo'])

for celular in dados['celulares']:
    print(f'{celular["modelo"]}: R$ {celular["preco"]}')

# Resultado esperado:
# TechPoint
# Centro
# Galaxy A55
# Galaxy A55: R$ 1800
# Moto G84: R$ 1300


# Macete para descobrir o caminho: ache o valor desejado
# e vá subindo. O "Centro" está em bairro, que está dentro
# de situacao. Então: dados['situacao']['bairro'].


# ============================================================
# 12. BUSCAR UM REGISTRO EM UMA LISTA DE DICIONÁRIOS
# ============================================================
#
# Percorremos a lista e comparamos o campo desejado.
# O return None fica FORA do for: só sabemos que o registro
# não existe depois de verificar todos.


def buscar(celulares, modelo):
    for celular in celulares:
        if celular['modelo'] == modelo:
            return celular

    return None


print(buscar(dados['celulares'], 'Moto G84'))
print(buscar(dados['celulares'], 'Nokia'))

# Resultado esperado:
# {'modelo': 'Moto G84', 'preco': 1300}
# None


# ============================================================
# 13. O QUE MUDA NA CONVERSÃO
# ============================================================
#
# Alguns dados não voltam iguais, porque o JSON
# tem menos tipos do que o Python:
#
# - Tuplas viram listas.
# - Chaves numéricas viram textos.


original = {1: 'um', 'posicao': (2, 3)}
convertido = json.loads(json.dumps(original))

print(convertido)

# Resultado esperado:
# {'1': 'um', 'posicao': [2, 3]}


# Outros tipos, como conjuntos (set), causam TypeError.

try:
    json.dumps({'numeros': {1, 2, 3}})
except TypeError:
    print('Esse tipo não pode ser convertido para JSON.')

# Resultado esperado:
# Esse tipo não pode ser convertido para JSON.


# ============================================================
# 14. EXEMPLO INTEGRADO — LISTA DE COMPRAS
# ============================================================
#
# Cada função cuida de uma parte:
#
# carregar()  — arquivo para Python (criada na seção 9).
# salvar()    — Python para arquivo.
# mostrar()   — Python para a tela.


def salvar(itens, nome_arquivo):
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump(itens, arquivo, ensure_ascii=False, indent=4)


def mostrar(itens):
    for item, quantidade in itens.items():
        print(f'{item}: {quantidade}')


def adicionar(itens, item, quantidade):
    if item in itens:
        itens[item] += quantidade
    else:
        itens[item] = quantidade


itens = carregar(ARQUIVO)

adicionar(itens, 'Leite', 1)
adicionar(itens, 'Café', 2)

salvar(itens, ARQUIVO)
mostrar(carregar(ARQUIVO))

# Resultado esperado:
# Leite: 6
# Pão: 5
# Arroz: 1
# Café: 2


# Apagando o arquivo usado nos exemplos.

os.remove(ARQUIVO)


# ============================================================
# 15. ERROS COMUNS
# ============================================================
#
# - Usar o texto em vez dos dados convertidos.
#   Errado: texto['nome']     Certo: dados['nome']
#
# - Colocar aspas em uma variável.
#   open('ARQUIVO') procura um arquivo chamado ARQUIVO.
#
# - Guardar o retorno do dump.
#   resultado = json.dump(...) deixa resultado com None.
#
# - Esquecer .items() ao percorrer chave e valor.
#   for item, quantidade in itens.items():
#
# - Alterar os dados e esquecer de salvar.
#   A mudança existe só no Python até o próximo dump.
