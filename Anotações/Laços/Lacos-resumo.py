    # ============================================================
# LAÇOS DE REPETIÇÃO EM PYTHON
# ============================================================
#
# Um laço executa um bloco de código repetidamente.
#
# Python possui dois comandos principais de repetição:
#
# for   — percorre os elementos de um objeto iterável.
# while — repete um bloco enquanto uma condição for verdadeira.
#
# Um iterável é um objeto cujos elementos podemos percorrer,
# como uma lista, uma tupla, um texto ou um dicionário.
#
# A indentação determina quais instruções pertencem ao laço.
#
# Nos exemplos com input(), os resultados mostram uma possível
# execução, incluindo os valores digitados pelo usuário.


# ============================================================
# 1. FOR — PERCORRER ELEMENTOS
# ============================================================
#
# A cada repetição, uma variável recebe o próximo elemento.
# O laço termina quando todos os elementos foram percorridos.
#
# Estrutura:
#
# for elemento in sequencia:
#     instruções
#
# O nome da variável é escolhido por você. Usar o singular
# para cada elemento costuma facilitar a leitura.


# Exemplo 1 — Percorrer uma lista de frutas.

frutas = ['maçã', 'banana', 'uva']

for fruta in frutas:
    print(f'Fruta disponível: {fruta}')

# Resultado esperado:
# Fruta disponível: maçã
# Fruta disponível: banana
# Fruta disponível: uva


# Exemplo 2 — Fazer um cálculo com cada elemento.

numeros = [2, 4, 6]

for numero in numeros:
    dobro = numero * 2
    print(f'O dobro de {numero} é {dobro}')

# Resultado esperado:
# O dobro de 2 é 4
# O dobro de 4 é 8
# O dobro de 6 é 12


# Exemplo 3 — Percorrer um texto, letra por letra.

for letra in 'Python':
    print(letra)

# Resultado esperado:
# P
# y
# t
# h
# o
# n


# Exemplo 4 — Usar uma condição dentro do laço.

notas = [8, 4, 9, 5]



































for nota in notas:
    if nota >= 7:
        print(f'Nota {nota}: aprovado')
    else:
        print(f'Nota {nota}: abaixo da média')

# Resultado esperado:
# Nota 8: aprovado
# Nota 4: abaixo da média
# Nota 9: aprovado
# Nota 5: abaixo da média


# ============================================================
# 2. FOR COM RANGE — REPETIR USANDO NÚMEROS
# ============================================================
#
# range() fornece uma sequência de inteiros.
# É útil para repetir uma tarefa uma quantidade definida de vezes.
#
# Formas principais:
#
# range(fim)
# range(inicio, fim)
# range(inicio, fim, passo)
#
# O valor final sempre fica de fora.
# O passo pode ser positivo ou negativo, mas nunca zero.


# Exemplo 1 — Repetir três vezes.

for vez in range(3):
    print('Estudando Python!')

# A variável vez recebe 0, depois 1 e depois 2.
#
# Resultado esperado:
# Estudando Python!
# Estudando Python!
# Estudando Python!


# Exemplo 2 — Contar de 1 até 5.

for numero in range(1, 6):
    print(numero)

# Resultado esperado:
# 1
# 2
# 3
# 4
# 5


# Exemplo 3 — Avançar de dois em dois.

for numero in range(0, 11, 2):
    print(numero)

# Resultado esperado:
# 0
# 2
# 4
# 6
# 8
# 10


# Exemplo 4 — Fazer uma contagem regressiva.

for numero in range(5, 0, -1):
    print(numero)

print('Começou!')

# Resultado esperado:
# 5
# 4
# 3
# 2
# 1
# Começou!


# ============================================================
# 3. WHILE — REPETIR ENQUANTO UMA CONDIÇÃO FOR VERDADEIRA
# ============================================================
#
# A condição é verificada antes de cada repetição.
#
# Se for verdadeira, o bloco executa e a condição é verificada
# novamente. Quando ela for falsa, o laço termina.
#
# Se a condição já começar falsa, o bloco não executa.
#
# Estrutura:
#
# while condicao:
#     instruções
#
# É útil quando o fim da repetição depende de algo que acontece
# durante a execução, como uma resposta do usuário.


# Exemplo 1 — Contar de 1 até 3.

contador = 1

while contador <= 3:
    print(contador)
    contador += 1

# contador += 1 equivale a contador = contador + 1.
#
# Sem esse incremento, contador continuaria valendo 1,
# a condição permaneceria verdadeira e o laço não terminaria.
#
# Resultado esperado:
# 1
# 2
# 3


# Exemplo 2 — Pedir uma resposta até o usuário acertar.

resposta = ''

while resposta != 'python':
    resposta = input('Qual linguagem estamos estudando? ').strip().lower()

print('Acertou!')

# != significa "diferente de".
# strip() remove espaços das extremidades do texto.
# lower() converte o texto para minúsculas.
#
# Exemplo de execução, digitando Java e depois Python:
# Qual linguagem estamos estudando? Java
# Qual linguagem estamos estudando? Python
# Acertou!


# Exemplo 3 — Validar se uma nota está no intervalo permitido.
# Aqui, assumimos que o usuário digitará um número válido.

nota = float(input('Digite uma nota de 0 a 10: '))

while nota < 0 or nota > 10:
    print('A nota precisa estar entre 0 e 10.')
    nota = float(input('Tente novamente: '))

print(f'Nota registrada: {nota}')

# Exemplo de execução, digitando 12 e depois 8:
# Digite uma nota de 0 a 10: 12
# A nota precisa estar entre 0 e 10.
# Tente novamente: 8
# Nota registrada: 8.0


# ============================================================
# 4. BREAK — ENCERRAR O LAÇO IMEDIATAMENTE
# ============================================================
#
# Funciona tanto em for quanto em while.
#
# Quando o Python encontra break, sai do laço e continua
# na primeira instrução depois dele.


# Exemplo 1 — Parar ao encontrar um nome.

nomes = ['Ana', 'Francisco', 'Pedro']

for nome in nomes:
    print(f'Verificando {nome}')

    if nome == 'Francisco':
        print('Encontrei!')
        break

# Pedro não será verificado.
#
# Resultado esperado:
# Verificando Ana
# Verificando Francisco
# Encontrei!


# Exemplo 2 — Receber produtos até o usuário pedir para sair.

compras = []

while True:
    produto = input('Digite um produto ou "sair": ').strip()

    if produto.lower() == 'sair':
        break

    compras.append(produto)

print(f'Lista final: {compras}')

# True é sempre verdadeiro.
# Neste exemplo, o encerramento acontece pelo break.
#
# Exemplo de execução, digitando arroz, feijão e sair:
# Digite um produto ou "sair": arroz
# Digite um produto ou "sair": feijão
# Digite um produto ou "sair": sair
# Lista final: ['arroz', 'feijão']


# ============================================================
# 5. CONTINUE — PULAR O RESTANTE DA REPETIÇÃO ATUAL
# ============================================================
#
# continue faz o laço seguir para a próxima repetição.
#
# As instruções abaixo dele, dentro do bloco, são ignoradas
# naquela repetição.


# Exemplo 1 — Mostrar todos os números, exceto o 3.

for numero in range(1, 6):
    if numero == 3:
        continue

    print(numero)

# Resultado esperado:
# 1
# 2
# 4
# 5


# Exemplo 2 — Ignorar valores negativos ao calcular uma soma.

valores = [10, -5, 20, -2, 30]
total = 0

for valor in valores:
    if valor < 0:
        continue

    total += valor

print(total)

# Resultado esperado:
# 60
#
# No while, tome cuidado para que continue não pule uma
# atualização necessária para o encerramento do laço.


# ============================================================
# 6. ACUMULAR, CONTAR E FILTRAR COM LAÇOS
# ============================================================
#
# Podemos criar variáveis antes do laço para guardar resultados.
# A cada repetição, atualizamos essas variáveis.


# Exemplo 1 — Somar os elementos manualmente.

numeros = [5, 10, 15]
total = 0

for numero in numeros:
    total += numero

print(total)

# Resultado esperado:
# 30
#
# Para apenas somar, também existe sum(numeros).
# O exemplo mostra como funciona um acumulador.


# Exemplo 2 — Contar notas maiores ou iguais a 7.

notas = [8, 4, 7, 9, 5]
quantidade = 0

for nota in notas:
    if nota >= 7:
        quantidade += 1

print(quantidade)

# Resultado esperado:
# 3


# Exemplo 3 — Criar uma lista apenas com os números pares.

numeros = [1, 2, 3, 4, 5, 6]
pares = []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)

print(pares)

# % calcula o resto da divisão.
# Um inteiro é par quando o resto da divisão por 2 é zero.
#
# Resultado esperado:
# [2, 4, 6]


# ============================================================
# 7. ENUMERATE — PERCORRER COM ÍNDICE E VALOR
# ============================================================
#
# enumerate() fornece pares com a posição e o elemento.
# É útil quando precisamos das duas informações.


# Exemplo 1 — Mostrar os índices reais da lista.

frutas = ['maçã', 'banana', 'uva']

for indice, fruta in enumerate(frutas):
    print(f'Índice {indice}: {fruta}')

# Resultado esperado:
# Índice 0: maçã
# Índice 1: banana
# Índice 2: uva


# Exemplo 2 — Numerar os itens para exibição.

for posicao, fruta in enumerate(frutas, start=1):
    print(f'{posicao}. {fruta}')

# start=1 muda a contagem produzida pelo enumerate.
# Os índices da lista continuam começando em zero.
#
# Resultado esperado:
# 1. maçã
# 2. banana
# 3. uva


# Exemplo 3 — Alterar elementos nas suas posições.

numeros = [2, 4, 6]

for indice, numero in enumerate(numeros):
    numeros[indice] = numero * 2

print(numeros)

# Resultado esperado:
# [4, 8, 12]
#
# Atribuir outro valor apenas à variável numero não substitui
# o elemento da lista. A atribuição pelo índice faz essa mudança.
#
# Evite adicionar ou remover elementos da mesma lista enquanto
# a percorre. Para filtrar, crie uma nova lista, como no exemplo
# dos números pares.


# ============================================================
# 8. ZIP — PERCORRER SEQUÊNCIAS EM PARALELO
# ============================================================
#
# zip() combina elementos que ocupam posições correspondentes.
# Por padrão, termina quando a menor sequência acaba.


nomes = ['Ana', 'Pedro', 'Francisco']
notas = [9, 7, 8]

for nome, nota in zip(nomes, notas):
    print(f'{nome} tirou {nota}')

# Resultado esperado:
# Ana tirou 9
# Pedro tirou 7
# Francisco tirou 8


# ============================================================
# 9. LAÇOS ANINHADOS — UM LAÇO DENTRO DE OUTRO
# ============================================================
#
# Para cada repetição do laço externo, o interno é executado.
# Isso permite percorrer listas de listas ou gerar combinações.


# Exemplo 1 — Percorrer uma matriz.

matriz = [
    [1, 2, 3],
    [4, 5, 6]
]

for linha in matriz:
    for numero in linha:
        print(numero)

# Primeiro percorremos os números da primeira linha.
# Depois, os números da segunda linha.
#
# Resultado esperado:
# 1
# 2
# 3
# 4
# 5
# 6


# Exemplo 2 — Combinar cada camiseta com cada tamanho.

cores = ['azul', 'preta']
tamanhos = ['P', 'M', 'G']

for cor in cores:
    for tamanho in tamanhos:
        print(f'Camiseta {cor}, tamanho {tamanho}')

# São 2 cores × 3 tamanhos = 6 combinações.
#
# Resultado esperado:
# Camiseta azul, tamanho P
# Camiseta azul, tamanho M
# Camiseta azul, tamanho G
# Camiseta preta, tamanho P
# Camiseta preta, tamanho M
# Camiseta preta, tamanho G
#
# Em laços aninhados, break encerra apenas o laço mais interno
# em que foi executado.


# ============================================================
# 10. ELSE EM LAÇOS
# ============================================================
#
# Tanto for quanto while aceitam else.
# Ele executa quando o laço termina normalmente, sem break.
#
# É útil em buscas, para agir quando nenhum elemento atende
# à condição procurada.


numeros = [1, 3, 5]

for numero in numeros:
    if numero % 2 == 0:
        print(f'Encontrei o número par {numero}')
        break
else:
    print('Nenhum número par foi encontrado.')

# Resultado esperado:
# Nenhum número par foi encontrado.


# ============================================================
# 11. COMPREENSÃO DE LISTA
# ============================================================
#
# É uma forma compacta de criar listas usando uma repetição.
# Prefira usá-la quando a transformação for simples e legível.


# Exemplo 1 — Dobrar os números.

numeros = [1, 2, 3, 4]

dobros = [numero * 2 for numero in numeros]

print(dobros)

# Resultado esperado:
# [2, 4, 6, 8]


# Exemplo 2 — Filtrar apenas os números pares.

pares = [numero for numero in numeros if numero % 2 == 0]

print(pares)

# Resultado esperado:
# [2, 4]


# ============================================================
# 12. PASS — DEIXAR UM BLOCO PARA IMPLEMENTAR DEPOIS
# ============================================================
#
# pass é uma instrução que não faz nada.
# Pode preencher um bloco que ainda será desenvolvido.
#
# O laço continua percorrendo todos os elementos normalmente.

for numero in range(3):
    pass

# Resultado esperado:
# Nenhuma saída, porque não existe print() neste exemplo.


# ============================================================
# 13. RETURN DENTRO DE UM LAÇO
# ============================================================
#
# return encerra a função inteira e devolve um resultado.
# Se estiver dentro de um laço, a repetição também termina.


def encontrar_primeiro_par(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            return numero

    return None  # Executa se nenhum número par for encontrado.


print(encontrar_primeiro_par([1, 3, 8, 10]))
print(encontrar_primeiro_par([1, 3, 5]))

# Resultado esperado:
# 8
# None
#
# Na primeira chamada, a função retorna ao encontrar 8.
# O número 10 nem chega a ser verificado.
#
# Na segunda chamada, o laço termina sem encontrar um par,
# e a função chega ao return None.