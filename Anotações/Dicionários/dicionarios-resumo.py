# ============================================================
# DICIONÁRIOS EM PYTHON
# ============================================================
#
# Um dicionário associa CHAVES a VALORES.
#
# Cada chave identifica um valor que podemos consultar.
# Criamos dicionários com chaves {} e pares chave: valor.
#
# Características principais:
#
# - São mutáveis: podemos adicionar, alterar e remover itens.
# - As chaves são únicas.
# - Os valores podem se repetir e ter tipos diferentes.
# - Preservam a ordem de inserção.
# - O acesso aos valores é feito pela chave.
#
# Os exemplos abaixo podem ser executados em sequência.


# ============================================================
# 1. CRIAR UM DICIONÁRIO
# ============================================================

aluno = {
    'nome': 'Francisco',
    'idade': 18,
    'curso': 'Computação'
}

print(aluno)

# Resultado esperado:
# {'nome': 'Francisco', 'idade': 18, 'curso': 'Computação'}


# Também podemos criar um dicionário vazio.

cadastro = {}

print(cadastro)
print(type(cadastro))

# Resultado esperado:
# {}
# <class 'dict'>


# ============================================================
# 2. CHAVES E VALORES PERMITIDOS
# ============================================================
#
# As chaves precisam ser hashable, ou seja, adequadas para
# identificação por hash. Strings, inteiros e tuplas compostas
# por elementos hashable são exemplos comuns.
#
# Listas e dicionários não podem ser usados como chaves.
#
# Os valores podem ser números, textos, listas, dicionários
# e outros objetos.


dados = {
    'nome': 'Francisco',
    'notas': [8, 9, 7],
    'ativo': True,
    100: 'Código numérico',
    (2, 3): 'Posição'
}

print(dados['notas'])
print(dados[100])
print(dados[(2, 3)])

# Resultado esperado:
# [8, 9, 7]
# Código numérico
# Posição


# ============================================================
# 3. ACESSAR UM VALOR PELA CHAVE
# ============================================================
#
# Usamos dicionario[chave] para obter o valor associado.
#
# Uma chave numérica também é uma chave, sem representar
# necessariamente uma posição.


aluno = {
    'nome': 'Francisco',
    'idade': 18
}

print(aluno['nome'])
print(aluno['idade'])

# Resultado esperado:
# Francisco
# 18


# Se a chave não existir, o acesso com [] causa KeyError.
#
# Exemplo que causaria erro:
# print(aluno['telefone'])
#
# Erro esperado:
# KeyError: 'telefone'


# ============================================================
# 4. GET — CONSULTAR SEM CAUSAR KEYERROR
# ============================================================
#
# get(chave) retorna o valor se a chave existir.
# Se ela estiver ausente, retorna None.
#
# get(chave, padrao) permite escolher um resultado alternativo.
# Essa consulta não adiciona a chave ao dicionário.


print(aluno.get('nome'))
print(aluno.get('telefone'))
print(aluno.get('telefone', 'Não informado'))
print(aluno)

# Resultado esperado:
# Francisco
# None
# Não informado
# {'nome': 'Francisco', 'idade': 18}


# ============================================================
# 5. ADICIONAR E ALTERAR ITENS
# ============================================================
#
# A atribuição dicionario[chave] = valor:
#
# - Adiciona um item quando a chave ainda não existe.
# - Substitui o valor quando a chave já existe.


aluno = {
    'nome': 'Francisco',
    'idade': 18
}

aluno['curso'] = 'Computação'
aluno['idade'] = 19

print(aluno)

# Resultado esperado:
# {'nome': 'Francisco', 'idade': 19, 'curso': 'Computação'}


# Chaves repetidas ficam associadas ao último valor atribuído.

produto = {
    'preco': 10,
    'preco': 15
}

print(produto)

# Resultado esperado:
# {'preco': 15}


# ============================================================
# 6. UPDATE — ATUALIZAR VÁRIOS ITENS
# ============================================================
#
# update() recebe pares de chaves e valores.
# Atualiza chaves existentes e acrescenta novas.


aluno = {
    'nome': 'Francisco',
    'idade': 18
}

aluno.update({
    'idade': 19,
    'cidade': 'Aracaju'
})

print(aluno)

# Resultado esperado:
# {'nome': 'Francisco', 'idade': 19, 'cidade': 'Aracaju'}


# update() altera o dicionário e retorna None.

retorno = aluno.update({'idade': 20})

print(retorno)
print(aluno['idade'])

# Resultado esperado:
# None
# 20


# ============================================================
# 7. REMOVER ITENS
# ============================================================


# Exemplo 1 — del remove um item pela chave.

aluno = {
    'nome': 'Francisco',
    'idade': 18,
    'curso': 'Computação'
}

del aluno['idade']

print(aluno)

# Resultado esperado:
# {'nome': 'Francisco', 'curso': 'Computação'}
#
# Se a chave estiver ausente, del causa KeyError.


# Exemplo 2 — pop() remove e retorna o valor associado.

curso_removido = aluno.pop('curso')

print(curso_removido)
print(aluno)

# Resultado esperado:
# Computação
# {'nome': 'Francisco'}


# Podemos fornecer um resultado padrão caso a chave não exista.

telefone = aluno.pop('telefone', 'Não cadastrado')

print(telefone)

# Resultado esperado:
# Não cadastrado
#
# Sem o padrão, uma chave ausente causaria KeyError.


# Exemplo 3 — popitem() remove e retorna o último par inserido.

produto = {
    'nome': 'Caderno',
    'preco': 15,
    'estoque': 8
}

item_removido = produto.popitem()

print(item_removido)
print(produto)

# Resultado esperado:
# ('estoque', 8)
# {'nome': 'Caderno', 'preco': 15}
#
# O par retornado é uma tupla.
# Em um dicionário vazio, popitem() causa KeyError.


# Exemplo 4 — clear() remove todos os itens.

produto.clear()

print(produto)

# Resultado esperado:
# {}


# ============================================================
# 8. VERIFICAR SE UMA CHAVE OU UM VALOR EXISTE
# ============================================================
#
# in e not in verificam as CHAVES quando usados diretamente
# com um dicionário.
#
# Para procurar entre os valores, usamos values().


aluno = {
    'nome': 'Francisco',
    'idade': 18
}

print('nome' in aluno)
print('telefone' not in aluno)
print('Francisco' in aluno)
print('Francisco' in aluno.values())

# Resultado esperado:
# True
# True
# False
# True


# ============================================================
# 9. LEN — CONTAR OS ITENS
# ============================================================
#
# len() informa a quantidade de pares chave: valor.
# Uma lista armazenada como valor continua pertencendo
# a apenas um item do dicionário.


aluno = {
    'nome': 'Francisco',
    'notas': [8, 9, 7]
}

print(len(aluno))
print(len(aluno['notas']))

# Resultado esperado:
# 2
# 3


# ============================================================
# 10. KEYS, VALUES E ITEMS
# ============================================================
#
# keys()   — fornece uma visão das chaves.
# values() — fornece uma visão dos valores.
# items()  — fornece uma visão dos pares (chave, valor).
#
# Essas visões acompanham alterações no dicionário.
# Podemos convertê-las em listas com list().


aluno = {
    'nome': 'Francisco',
    'idade': 18
}

print(list(aluno.keys()))
print(list(aluno.values()))
print(list(aluno.items()))

# Resultado esperado:
# ['nome', 'idade']
# ['Francisco', 18]
# [('nome', 'Francisco'), ('idade', 18)]


# Exemplo de uma visão acompanhando uma alteração.

chaves = aluno.keys()
aluno['curso'] = 'Computação'

print(list(chaves))

# Resultado esperado:
# ['nome', 'idade', 'curso']


# ============================================================
# 11. PERCORRER UM DICIONÁRIO COM FOR
# ============================================================

aluno = {
    'nome': 'Francisco',
    'idade': 18
}


# Exemplo 1 — Percorrer as chaves.

for chave in aluno:
    print(chave)

# Resultado esperado:
# nome
# idade


# Exemplo 2 — Percorrer os valores.

for valor in aluno.values():
    print(valor)

# Resultado esperado:
# Francisco
# 18


# Exemplo 3 — Percorrer chaves e valores juntos.
# Cada par produzido por items() é desempacotado
# nas variáveis chave e valor.

for chave, valor in aluno.items():
    print(f'{chave} = {valor}')

# Resultado esperado:
# nome = Francisco
# idade = 18


# Evite adicionar ou remover chaves enquanto percorre
# o próprio dicionário. Isso pode causar RuntimeError.
#
# Substituir os valores de chaves existentes é permitido.


# ============================================================
# 12. LISTAS DENTRO DE DICIONÁRIOS
# ============================================================
#
# Podemos acessar uma lista pela chave e manipular
# seus elementos normalmente.


aluno = {
    'nome': 'Francisco',
    'notas': [8, 7]
}

aluno['notas'].append(9)

media = sum(aluno['notas']) / len(aluno['notas'])

print(aluno['notas'])
print(f'Média de {aluno["nome"]}: {media:.1f}')

# Resultado esperado:
# [8, 7, 9]
# Média de Francisco: 8.0


# ============================================================
# 13. DICIONÁRIOS ANINHADOS
# ============================================================
#
# Um dicionário pode conter outros dicionários.
# Usamos uma sequência de chaves para acessar os dados.


turma = {
    'aluno1': {
        'nome': 'Francisco',
        'nota': 8
    },
    'aluno2': {
        'nome': 'Ana',
        'nota': 9
    }
}

print(turma['aluno1']['nome'])

turma['aluno2']['nota'] = 10

print(turma['aluno2']['nota'])

# Resultado esperado:
# Francisco
# 10


# ============================================================
# 14. LISTAS DE DICIONÁRIOS
# ============================================================
#
# Uma lista de dicionários permite agrupar vários registros.
# Cada dicionário representa um registro com seus próprios dados.


alunos = [
    {'nome': 'Francisco', 'nota': 8},
    {'nome': 'Ana', 'nota': 9},
    {'nome': 'Pedro', 'nota': 6}
]

for aluno in alunos:
    print(f'{aluno["nome"]} tirou {aluno["nota"]}')

# Resultado esperado:
# Francisco tirou 8
# Ana tirou 9
# Pedro tirou 6


# ============================================================
# 15. COPIAR UM DICIONÁRIO
# ============================================================
#
# Atribuir um dicionário a outra variável compartilha
# o mesmo objeto.


original = {'nome': 'Francisco'}
outro = original

outro['nome'] = 'Ana'

print(original)

# Resultado esperado:
# {'nome': 'Ana'}


# copy() cria uma cópia superficial do dicionário.

original = {'nome': 'Francisco'}
copia = original.copy()

copia['nome'] = 'Ana'

print(original)
print(copia)

# Resultado esperado:
# {'nome': 'Francisco'}
# {'nome': 'Ana'}


# Em uma cópia superficial, objetos internos continuam
# compartilhados, como uma lista de notas.

original = {'notas': [8, 7]}
copia = original.copy()

copia['notas'].append(9)

print(original)
print(copia)

# Resultado esperado:
# {'notas': [8, 7, 9]}
# {'notas': [8, 7, 9]}


# Para copiar também essas estruturas internas,
# podemos usar deepcopy().

from copy import deepcopy

original = {'notas': [8, 7]}
copia = deepcopy(original)

copia['notas'].append(9)

print(original)
print(copia)

# Resultado esperado:
# {'notas': [8, 7]}
# {'notas': [8, 7, 9]}


# ============================================================
# 16. SETDEFAULT — CONSULTAR OU INSERIR UM PADRÃO
# ============================================================
#
# setdefault(chave, padrao):
#
# - Retorna o valor existente, se a chave já estiver presente.
# - Insere e retorna o padrão, se a chave estiver ausente.
#
# Se omitirmos o padrão, ele será None.


aluno = {'nome': 'Francisco'}

cidade = aluno.setdefault('cidade', 'Aracaju')

print(cidade)
print(aluno)

# Resultado esperado:
# Aracaju
# {'nome': 'Francisco', 'cidade': 'Aracaju'}


# Uma segunda chamada preserva o valor já cadastrado.

cidade = aluno.setdefault('cidade', 'Recife')

print(cidade)
print(aluno['cidade'])

# Resultado esperado:
# Aracaju
# Aracaju


# ============================================================
# 17. COMBINAR DICIONÁRIOS
# ============================================================
#
# O operador | cria um novo dicionário combinando os itens.
# Em chaves repetidas, prevalece o valor do dicionário à direita.


dados_basicos = {
    'nome': 'Francisco',
    'idade': 18
}

atualizacoes = {
    'idade': 19,
    'curso': 'Computação'
}

completo = dados_basicos | atualizacoes

print(completo)
print(dados_basicos)

# Resultado esperado:
# {'nome': 'Francisco', 'idade': 19, 'curso': 'Computação'}
# {'nome': 'Francisco', 'idade': 18}


# ============================================================
# 18. COMPREENSÃO DE DICIONÁRIO
# ============================================================
#
# Permite criar um dicionário a partir de uma repetição.
#
# Estrutura:
#
# {chave: valor for elemento in sequencia}


# Exemplo 1 — Associar cada número ao seu quadrado.

quadrados = {numero: numero ** 2 for numero in range(1, 4)}

print(quadrados)

# Resultado esperado:
# {1: 1, 2: 4, 3: 9}


# Exemplo 2 — Filtrar um dicionário existente.

notas = {
    'Francisco': 8,
    'Ana': 9,
    'Pedro': 6
}

aprovados = {
    nome: nota
    for nome, nota in notas.items()
    if nota >= 7
}

print(aprovados)

# Resultado esperado:
# {'Francisco': 8, 'Ana': 9}


# ============================================================
# 19. CONTAR OCORRÊNCIAS COM UM DICIONÁRIO
# ============================================================
#
# Podemos usar cada elemento como chave e sua quantidade
# de ocorrências como valor.
#
# get(fruta, 0) fornece zero quando a fruta aparece
# pela primeira vez. Depois, somamos uma ocorrência.


frutas = ['uva', 'maçã', 'uva', 'banana', 'maçã', 'uva']
contagem = {}

for fruta in frutas:
    contagem[fruta] = contagem.get(fruta, 0) + 1

print(contagem)

# Resultado esperado:
# {'uva': 3, 'maçã': 2, 'banana': 1}


# ============================================================
# 20. USAR DICIONÁRIOS COM FUNÇÕES
# ============================================================
#
# Uma função pode receber um dicionário e consultar seus dados.
# Também pode retornar um novo dicionário.


def analisar_aluno(aluno):
    media = sum(aluno['notas']) / len(aluno['notas'])

    if media >= 7:
        situacao = 'Aprovado'
    elif media >= 5:
        situacao = 'Recuperação'
    else:
        situacao = 'Reprovado'

    return {
        'nome': aluno['nome'],
        'media': media,
        'situacao': situacao
    }


# A função espera as chaves 'nome' e 'notas',
# com pelo menos uma nota numérica.

aluno = {
    'nome': 'Francisco',
    'notas': [8, 6, 7]
}

resultado = analisar_aluno(aluno)

print(resultado)
print(resultado['situacao'])

# Resultado esperado:
# {'nome': 'Francisco', 'media': 7.0, 'situacao': 'Aprovado'}
# Aprovado