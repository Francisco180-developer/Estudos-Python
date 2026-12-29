# ============================================================
# APIS EM PYTHON
# ============================================================
#
# Um site comum responde com uma PÁGINA, feita para pessoas.
# Uma API responde com DADOS, feitos para programas.
# Esses dados costumam vir em JSON.
#
# Comparação com um restaurante:
#
# - O cliente é o seu programa.
# - O garçom é a API: leva o pedido e traz a resposta.
# - A cozinha é o servidor.
# - O cardápio é a documentação: diz o que dá para pedir.
#
# Caminho completo:
#
# montar a url -> pedir -> ler o texto -> converter -> usar
#
# Os exemplos abaixo podem ser executados em sequência.
# Alguns precisam de internet. Neles, os valores mostrados
# são uma possível execução, pois os dados mudam.


import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


# ============================================================
# 1. REQUISIÇÃO E RESPOSTA
# ============================================================
#
# Requisição (request): o pedido feito pelo programa.
# Resposta (response): o que o servidor devolve.
#
# Principais tipos de requisição:
#
# GET  — buscar dados. É o que urlopen(url) faz.
# POST — enviar dados, como um cadastro.


# ============================================================
# 2. PARTES DE UMA URL
# ============================================================
#
# https://api.open-meteo.com/v1/forecast?latitude=-12.97&longitude=-38.50
#
# https://api.open-meteo.com   o servidor
# /v1/forecast                 o que queremos: a previsão
# ?                            daqui em diante, os parâmetros
# latitude=-12.97              um parâmetro: nome=valor
# &                            separa os parâmetros
#
# Os nomes dos parâmetros são definidos pela API
# e ficam na documentação dela. Não é preciso decorar.
#
# Algumas APIs recebem o valor no próprio caminho:
#
# https://viacep.com.br/ws/01001000/json/


# ============================================================
# 3. MONTAR A URL COM F-STRING
# ============================================================
#
# A url é um texto. Usamos variáveis nas partes que mudam.
#
# As variáveis precisam existir ANTES dessa linha,
# porque a f-string é montada na hora em que é executada.


cidades = {
    'Salvador': {'lat': -12.97, 'lon': -38.50},
    'Recife': {'lat': -8.05, 'lon': -34.88}
}

cidade = 'Recife'

lat = cidades[cidade]['lat']
lon = cidades[cidade]['lon']

url = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m'

print(url)

# Resultado esperado, em uma única linha:
# https://api.open-meteo.com/v1/forecast?latitude=-8.05&longitude=-34.88&current=temperature_2m


# ============================================================
# 4. FAZER O PEDIDO E CONVERTER A RESPOSTA
# ============================================================
#
# urlopen(url)       faz o pedido.
# .read()            lê o conteúdo, em bytes.
# .decode('utf-8')   transforma os bytes em texto.
# json.loads(texto)  transforma o texto em dicionário ou lista.
#
# Quem é convertida é a RESPOSTA. A url continua sendo
# apenas o texto do pedido.
#
# timeout=10 desiste se o servidor demorar 10 segundos.


try:
    with urlopen(url, timeout=10) as resposta:
        texto = resposta.read().decode('utf-8')
except URLError:
    print('Não foi possível obter a temperatura.')
else:
    dados = json.loads(texto)
    print(f'{cidade} agora: {dados["current"]["temperature_2m"]} graus')

# Exemplo de execução:
# Recife agora: 29.2 graus


# Dica: para conhecer uma resposta nova, mostre-a organizada.
#
# print(json.dumps(dados, indent=4, ensure_ascii=False))
#
# Também é possível colar a url no navegador.


# ============================================================
# 5. A RESPOSTA PODE SER UM DICIONÁRIO OU UMA LISTA
# ============================================================
#
# Olhe o primeiro caractere da resposta:
#
# { — dicionário. Acesse pelas chaves.
# [ — lista. Percorra com for.
#
# O texto abaixo imita a resposta de uma API de feriados,
# para o exemplo funcionar sem internet.


texto = '''[
    {"date": "2027-01-01", "localName": "Confraternização Universal"},
    {"date": "2027-02-08", "localName": "Carnaval"},
    {"date": "2027-02-09", "localName": "Carnaval"}
]'''

feriados = json.loads(texto)

for feriado in feriados:
    print(f'{feriado["date"]} - {feriado["localName"]}')

print(f'Total: {len(feriados)} feriados')

# Resultado esperado:
# 2027-01-01 - Confraternização Universal
# 2027-02-08 - Carnaval
# 2027-02-09 - Carnaval
# Total: 3 feriados


# Cuidado: a chave pertence a cada feriado, não à lista.
# feriados['date'] causaria TypeError.


# ============================================================
# 6. CÓDIGOS DE RESPOSTA
# ============================================================
#
# Toda resposta traz um código:
#
# 200        deu certo
# 400        o pedido está errado
# 401 e 403  sem permissão
# 404        o endereço não existe
# 429        pedidos demais em pouco tempo
# 500        problema no servidor
#
# Macete pelo primeiro número:
#
# 2 — deu certo.
# 4 — o problema está no pedido.
# 5 — o problema está no servidor.


# ============================================================
# 7. HTTPERROR E URLERROR
# ============================================================
#
# HTTPError
# O servidor respondeu, mas com um código de erro.
#
# URLError
# Não houve resposta, como quando estamos sem internet.
#
# HTTPError é um TIPO de URLError. Por isso ele vem primeiro.
# Se tratarmos apenas URLError, um pedido errado também
# mostrará a mensagem de falta de internet.
#
# O CEP abaixo tem apenas 3 números, e o site o recusa.


try:
    with urlopen('https://viacep.com.br/ws/123/json/', timeout=10) as resposta:
        texto = resposta.read().decode('utf-8')
except HTTPError as erro:
    print(f'O servidor recusou o pedido. Código: {erro.code}')
except URLError:
    print('Não foi possível conectar.')

# Exemplo de execução, com internet:
# O servidor recusou o pedido. Código: 400


# ============================================================
# 8. VALIDAR ANTES DE PEDIR
# ============================================================
#
# Sempre que possível, confira os dados antes do pedido.
# Assim evitamos uma requisição que já sabemos que falhará.
#
# O CEP fica como TEXTO: int('01001000') perderia o zero
# do começo.
#
# len(cep)       quantidade de caracteres.
# cep.isdigit()  True se houver apenas números.


def cep_valido(cep):
    return len(cep) == 8 and cep.isdigit()


print(cep_valido('01001000'))
print(cep_valido('123'))
print(cep_valido('abcdefgh'))

# Resultado esperado:
# True
# False
# False


# ============================================================
# 9. RESPOSTA CORRETA, MAS SEM RESULTADO
# ============================================================
#
# Às vezes o pedido funciona, mas não há o que devolver.
# Cada API avisa isso do seu jeito.
#
# O ViaCEP responde {"erro": "true"} para um CEP inexistente.
# Verificamos se a chave existe antes de usar os dados.


dados = json.loads('{"erro": "true"}')

if 'erro' in dados:
    print('CEP não encontrado')
else:
    print(dados['logradouro'])

# Resultado esperado:
# CEP não encontrado


# ============================================================
# 10. EXEMPLO INTEGRADO — BUSCAR UM ENDEREÇO
# ============================================================
#
# A função sempre RETORNA um texto, em qualquer situação.
# Quem chama decide o que fazer com ele, como imprimir.
#
# Ordem: validar -> montar a url -> pedir -> converter
#        -> verificar o resultado -> retornar


def buscar_endereco(cep):
    if not cep_valido(cep):
        return 'O CEP precisa ter 8 números'

    url = f'https://viacep.com.br/ws/{cep}/json/'

    try:
        with urlopen(url, timeout=10) as resposta:
            texto = resposta.read().decode('utf-8')
    except HTTPError as erro:
        return f'O servidor recusou o pedido. Código: {erro.code}'
    except URLError:
        return 'Não foi possível conectar. Verifique sua internet'

    dados = json.loads(texto)

    if 'erro' in dados:
        return 'CEP não encontrado'

    return f'{dados["logradouro"]}, {dados["bairro"]}\n{dados["localidade"]} - {dados["uf"]}'


print(buscar_endereco('01001000'))
print(buscar_endereco('123'))
print(buscar_endereco('99999999'))

# Exemplo de execução, com internet:
# Praça da Sé, Sé
# São Paulo - SP
# O CEP precisa ter 8 números
# CEP não encontrado


# ============================================================
# 11. CUIDADOS PRINCIPAIS
# ============================================================
#
# - Algumas APIs exigem uma chave de acesso, que funciona
#   como uma senha. Nunca envie essa chave para o GitHub.
#
# - Evite pedidos repetidos sem pausa, como em um while True.
#   O servidor pode bloquear seu acesso.
#
# - Cada API tem seus limites. A de feriados, por exemplo,
#   não aceita qualquer ano.
#
# - Use return na função e print na chamada.
#   return print(...) devolve None.
#
# - Coloque no try apenas o pedido, que depende da internet.


# ============================================================
# 12. APIS USADAS NOS EXERCÍCIOS
# ============================================================
#
# Nenhuma delas exigiu cadastro.
#
# Temperatura (Open-Meteo):
# https://api.open-meteo.com/v1/forecast?latitude=-12.97&longitude=-38.50&current=temperature_2m
#
# Endereço pelo CEP (ViaCEP):
# https://viacep.com.br/ws/01001000/json/
#
# Feriados do ano (Nager.Date):
# https://date.nager.at/api/v3/PublicHolidays/2027/BR
