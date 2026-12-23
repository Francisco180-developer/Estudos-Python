# ============================================================
# TUPLAS EM PYTHON
# ============================================================
#
# Uma tupla agrupa vários valores em uma única estrutura.
#
# Características principais:
#
# - São ordenadas: cada elemento ocupa uma posição.
# - São imutáveis: seus elementos não podem ser substituídos,
#   adicionados ou removidos depois da criação.
# - Permitem valores repetidos.
# - Podem conter valores de tipos diferentes.
# - Podem ser percorridas com for.
#
# São úteis para representar conjuntos de dados, como
# coordenadas, dimensões ou resultados retornados por funções.
#
# Os exemplos abaixo podem ser executados em sequência.


# ============================================================
# 1. CRIAR UMA TUPLA
# ============================================================
#
# Geralmente escrevemos os elementos entre parênteses,
# separados por vírgulas.


frutas = ('maçã', 'banana', 'uva')

print(frutas)
print(type(frutas))

# Resultado esperado:
# ('maçã', 'banana', 'uva')
# <class 'tuple'>


# Os parênteses podem ser omitidos neste tipo de atribuição.
# A vírgula é que forma a tupla.

coordenadas = 10, 20

print(coordenadas)
print(type(coordenadas))

# Resultado esperado:
# (10, 20)
# <class 'tuple'>


# ============================================================
# 2. TUPLA VAZIA E TUPLA COM UM ELEMENTO
# ============================================================


# Exemplo 1 — Tupla vazia.

vazia = ()

print(vazia)
print(len(vazia))

# Resultado esperado:
# ()
# 0


# Exemplo 2 — Tupla com um único elemento.
# A vírgula final é necessária.

fruta = ('maçã',)

print(fruta)
print(type(fruta))

# Resultado esperado:
# ('maçã',)
# <class 'tuple'>


# Apenas colocar parênteses ao redor de um texto
# mantém esse valor como uma string.

texto = ('maçã')

print(texto)
print(type(texto))

# Resultado esperado:
# maçã
# <class 'str'>


# ============================================================
# 3. ACESSAR ELEMENTOS POR ÍNDICE
# ============================================================
#
# Os índices começam em zero.
# Índices negativos contam a partir do final.


frutas = ('maçã', 'banana', 'uva')

print(frutas[0])
print(frutas[1])
print(frutas[-1])
print(frutas[-2])

# Resultado esperado:
# maçã
# banana
# uva
# banana


# Acessar uma posição inexistente gera IndexError.

try:
    print(frutas[3])
except IndexError:
    print('Essa posição não existe.')

# Resultado esperado:
# Essa posição não existe.


# ============================================================
# 4. FATIAMENTO — OBTER PARTE DA TUPLA
# ============================================================
#
# Usamos a estrutura:
#
# tupla[inicio:fim:passo]
#
# O índice final fica de fora.
# O fatiamento produz uma tupla com os elementos selecionados.


numeros = (10, 20, 30, 40, 50)

print(numeros[1:4])
print(numeros[:3])
print(numeros[3:])
print(numeros[::2])
print(numeros[::-1])

# Resultado esperado:
# (20, 30, 40)
# (10, 20, 30)
# (40, 50)
# (10, 30, 50)
# (50, 40, 30, 20, 10)


# ============================================================
# 5. IMUTABILIDADE
# ============================================================
#
# Não podemos substituir um elemento de uma tupla
# atribuindo um novo valor ao seu índice.


frutas = ('maçã', 'banana', 'uva')

try:
    frutas[0] = 'pera'
except TypeError:
    print('Não é possível substituir um elemento da tupla.')

print(frutas)

# Resultado esperado:
# Não é possível substituir um elemento da tupla.
# ('maçã', 'banana', 'uva')


# Tuplas também não possuem os métodos de alteração
# de listas, como append(), remove() e pop().

try:
    frutas.append('pera')
except AttributeError:
    print('Tuplas não possuem o método append().')

# Resultado esperado:
# Tuplas não possuem o método append().


# ============================================================
# 6. REATRIBUIR UMA VARIÁVEL
# ============================================================
#
# A imutabilidade pertence à tupla.
# A variável pode receber uma referência a outra tupla.


ponto = (2, 3)
ponto_anterior = ponto

ponto = (8, 9)

print(ponto)
print(ponto_anterior)

# Resultado esperado:
# (8, 9)
# (2, 3)
#
# A tupla original continua com os mesmos elementos.
# A variável ponto passou a se referir a outra tupla.


# ============================================================
# 7. OBJETOS MUTÁVEIS DENTRO DE TUPLAS
# ============================================================
#
# Uma tupla pode conter uma lista.
# A lista interna continua permitindo alterações.
#
# A tupla mantém a referência para essa mesma lista.


aluno = ('Francisco', [8, 7])

aluno[1].append(9)

print(aluno)

# Resultado esperado:
# ('Francisco', [8, 7, 9])


# Entretanto, substituir a lista inteira em sua posição
# continua sendo uma alteração proibida na tupla.

try:
    aluno[1] = [10, 10]
except TypeError:
    print('Não é possível substituir a lista dentro da tupla.')

# Resultado esperado:
# Não é possível substituir a lista dentro da tupla.


# ============================================================
# 8. LEN, SUM, MIN E MAX
# ============================================================
#
# len() informa a quantidade de elementos.
# sum() soma valores numéricos.
# min() e max() encontram o menor e o maior elemento,
# desde que os elementos possam ser comparados.


notas = (8, 6, 10)

print(len(notas))
print(sum(notas))
print(min(notas))
print(max(notas))

media = sum(notas) / len(notas)

print(media)

# Resultado esperado:
# 3
# 24
# 6
# 10
# 8.0
#
# A divisão usada para a média exige uma tupla não vazia.


# ============================================================
# 9. IN E NOT IN — VERIFICAR ELEMENTOS
# ============================================================
#
# in verifica se um valor está presente.
# not in verifica se ele está ausente.


frutas = ('maçã', 'banana', 'uva')

print('uva' in frutas)
print('pera' in frutas)
print('pera' not in frutas)

# Resultado esperado:
# True
# False
# True


# ============================================================
# 10. COUNT — CONTAR OCORRÊNCIAS
# ============================================================
#
# count(valor) informa quantas vezes um valor aparece.


numeros = (1, 2, 2, 3, 2, 4)

print(numeros.count(2))
print(numeros.count(5))

# Resultado esperado:
# 3
# 0


# ============================================================
# 11. INDEX — LOCALIZAR UM VALOR
# ============================================================
#
# index(valor) retorna o índice da primeira ocorrência.
# Se o valor estiver ausente, gera ValueError.


frutas = ('maçã', 'banana', 'uva', 'banana')

print(frutas.index('banana'))

# Resultado esperado:
# 1


# Podemos indicar o índice inicial da busca.
# A busca abaixo começa na posição 2.

print(frutas.index('banana', 2))

# Resultado esperado:
# 3


try:
    print(frutas.index('pera'))
except ValueError:
    print('A fruta não está na tupla.')

# Resultado esperado:
# A fruta não está na tupla.


# ============================================================
# 12. PERCORRER UMA TUPLA COM FOR
# ============================================================

frutas = ('maçã', 'banana', 'uva')

for fruta in frutas:
    print(f'Fruta: {fruta}')

# Resultado esperado:
# Fruta: maçã
# Fruta: banana
# Fruta: uva


# enumerate() fornece o índice junto do elemento.

for indice, fruta in enumerate(frutas):
    print(f'{indice}: {fruta}')

# Resultado esperado:
# 0: maçã
# 1: banana
# 2: uva


# ============================================================
# 13. EMPACOTAMENTO E DESEMPACOTAMENTO
# ============================================================
#
# Empacotar significa reunir valores em uma tupla.
# Desempacotar significa distribuir os elementos em variáveis.


# Exemplo 1 — Empacotar dados.

pessoa = ('Francisco', 18, 'Computação')

print(pessoa)

# Resultado esperado:
# ('Francisco', 18, 'Computação')


# Exemplo 2 — Desempacotar os elementos.
# A ordem das variáveis corresponde à ordem dos elementos.

nome, idade, curso = pessoa

print(nome)
print(idade)
print(curso)

# Resultado esperado:
# Francisco
# 18
# Computação


# Sem um alvo com *, a quantidade de variáveis deve
# corresponder à quantidade de elementos.

try:
    nome, idade = pessoa
except ValueError:
    print('A quantidade de variáveis não corresponde aos elementos.')

# Resultado esperado:
# A quantidade de variáveis não corresponde aos elementos.


# ============================================================
# 14. DESEMPACOTAMENTO COM *
# ============================================================
#
# Uma variável precedida de * recebe os elementos restantes.
# Esses elementos são reunidos em uma LISTA.
#
# Podemos usar apenas um alvo com * por desempacotamento.


# Exemplo 1 — Separar o primeiro elemento dos demais.

numeros = (10, 20, 30, 40)

primeiro, *restante = numeros

print(primeiro)
print(restante)
print(type(restante))

# Resultado esperado:
# 10
# [20, 30, 40]
# <class 'list'>


# Exemplo 2 — Separar as extremidades e os elementos centrais.

primeiro, *meio, ultimo = numeros

print(primeiro)
print(meio)
print(ultimo)

# Resultado esperado:
# 10
# [20, 30]
# 40


# Exemplo 3 — O alvo com * pode receber uma lista vazia.

primeiro, *restante = (10,)

print(primeiro)
print(restante)

# Resultado esperado:
# 10
# []


# ============================================================
# 15. CONCATENAR E REPETIR TUPLAS
# ============================================================
#
# + combina tuplas e produz uma tupla com todos os elementos.
# * repete os elementos a quantidade indicada.


primeira = (1, 2)
segunda = (3, 4)

combinada = primeira + segunda

print(combinada)
print(primeira)

# Resultado esperado:
# (1, 2, 3, 4)
# (1, 2)


repetida = ('Olá',) * 3

print(repetida)

# Resultado esperado:
# ('Olá', 'Olá', 'Olá')


# += também funciona com tuplas.
# Ele atribui à variável a tupla resultante da concatenação.

numeros = (1, 2)
anterior = numeros

numeros += (3,)

print(numeros)
print(anterior)

# Resultado esperado:
# (1, 2, 3)
# (1, 2)


# ============================================================
# 16. CONVERTER ENTRE LISTA E TUPLA
# ============================================================
#
# list() cria uma lista a partir de um iterável.
# tuple() cria uma tupla a partir de um iterável.


frutas = ('maçã', 'banana')

lista_frutas = list(frutas)
lista_frutas.append('uva')

nova_tupla = tuple(lista_frutas)

print(frutas)
print(lista_frutas)
print(nova_tupla)

# Resultado esperado:
# ('maçã', 'banana')
# ['maçã', 'banana', 'uva']
# ('maçã', 'banana', 'uva')
#
# Essas conversões são superficiais.
# Objetos internos mutáveis, como listas, podem continuar
# compartilhados entre as estruturas.


# Uma string é percorrida caractere por caractere por tuple().

letras = tuple('ABC')

print(letras)

# Resultado esperado:
# ('A', 'B', 'C')


# ============================================================
# 17. ORDENAR OS ELEMENTOS
# ============================================================
#
# Tuplas não possuem o método sort().
# sorted() recebe os elementos e retorna uma LISTA ordenada.
#
# Para obter uma tupla ordenada, convertemos essa lista.


numeros = (3, 1, 2)

ordenados = sorted(numeros)
tupla_ordenada = tuple(ordenados)

print(numeros)
print(ordenados)
print(tupla_ordenada)

# Resultado esperado:
# (3, 1, 2)
# [1, 2, 3]
# (1, 2, 3)


# ============================================================
# 18. TUPLAS ANINHADAS
# ============================================================
#
# Uma tupla pode conter outras tuplas.
# Usamos índices sucessivos para acessar os elementos internos.


pontos = (
    (2, 3),
    (5, 8),
    (1, 4)
)

print(pontos[0])
print(pontos[1][0])

# Resultado esperado:
# (2, 3)
# 5


# Também podemos desempacotar cada tupla durante o for.

for x, y in pontos:
    print(f'x = {x}, y = {y}')

# Resultado esperado:
# x = 2, y = 3
# x = 5, y = 8
# x = 1, y = 4


# ============================================================
# 19. RETORNAR VÁRIOS VALORES DE UMA FUNÇÃO
# ============================================================
#
# Ao escrever return valor1, valor2, a função retorna
# uma tupla contendo esses valores.
#
# Podemos guardar a tupla inteira ou desempacotá-la.


def analisar_notas(notas):
    menor = min(notas)
    maior = max(notas)
    media = sum(notas) / len(notas)

    return menor, maior, media


# Esta função espera uma sequência não vazia de notas numéricas.

resultado = analisar_notas((8, 6, 10))

print(resultado)
print(type(resultado))

# Resultado esperado:
# (6, 10, 8.0)
# <class 'tuple'>


menor, maior, media = resultado

print(f'Menor nota: {menor}')
print(f'Maior nota: {maior}')
print(f'Média: {media}')

# Resultado esperado:
# Menor nota: 6
# Maior nota: 10
# Média: 8.0


# ============================================================
# 20. USAR TUPLAS COMO CHAVES DE DICIONÁRIOS
# ============================================================
#
# Uma tupla pode ser usada como chave se todos os seus
# elementos também forem hashable.
#
# Tuplas de inteiros são um exemplo comum.
# Uma tupla que contenha uma lista não pode ser usada como chave.


tabuleiro = {
    (0, 0): 'Torre',
    (0, 1): 'Cavalo'
}

print(tabuleiro[(0, 0)])
print(tabuleiro[(0, 1)])

# Resultado esperado:
# Torre
# Cavalo


# ============================================================
# 21. CRIAR UMA TUPLA COM UMA EXPRESSÃO GERADORA
# ============================================================
#
# A expressão abaixo, sozinha, cria um gerador:
#
# (numero * 2 for numero in range(4))
#
# Para reunir os resultados em uma tupla, usamos tuple().


dobros = tuple(numero * 2 for numero in range(4))

print(dobros)

# Resultado esperado:
# (0, 2, 4, 6)


# ============================================================
# 22. COMPARAR TUPLAS
# ============================================================
#
# == verifica se os elementos correspondentes são iguais.
# A ordem dos elementos participa da comparação.
#
# Comparações como < e > seguem a ordem lexicográfica:
# o primeiro par de elementos diferentes decide o resultado.
#
# Se uma tupla for um prefixo da outra, a menor em quantidade
# de elementos vem antes.


print((1, 2) == (1, 2))
print((1, 2) == (2, 1))
print((1, 9) < (2, 0))
print((1, 2) < (1, 2, 3))

# Resultado esperado:
# True
# False
# True
# True
#
# Comparações de ordem exigem que os elementos envolvidos
# possam ser comparados entre si.


# ============================================================
# 23. EXEMPLO INTEGRADO — DIMENSÕES DE UM RETÂNGULO
# ============================================================
#
# Uma tupla representa as dimensões.
# A função recebe essa tupla e retorna outra com os resultados.


def analisar_retangulo(dimensoes):
    largura, altura = dimensoes

    area = largura * altura
    perimetro = 2 * (largura + altura)

    return area, perimetro


dimensoes = (5, 3)

area, perimetro = analisar_retangulo(dimensoes)

print(f'Dimensões: {dimensoes}')
print(f'Área: {area}')
print(f'Perímetro: {perimetro}')

# Resultado esperado:
# Dimensões: (5, 3)
# Área: 15
# Perímetro: 16