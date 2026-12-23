# ============================================================
# FUNÇÕES EM PYTHON
# ============================================================
# Uma função reúne instruções para realizar uma tarefa.
# Depois de defini-la, podemos chamá-la sempre que necessário.
#
# Funções ajudam a:
#
# - Reutilizar código.
# - Organizar o programa em tarefas menores.
# - Receber dados e produzir resultados.
# - Facilitar a leitura e a manutenção.
#
# Os exemplos abaixo podem ser executados em sequência.


# ============================================================
# 1. DEFINIR E CHAMAR UMA FUNÇÃO
# ============================================================
#
# Usamos def para definir uma função.
# O bloco indentado contém suas instruções.
#
# Estrutura:
#
# def nome_da_funcao():
#     instruções
#
# A definição cria a função.
# A chamada com () executa seu corpo.


def cumprimentar():
    print('Olá, Francisco!')


cumprimentar()
cumprimentar()

# Resultado esperado:
# Olá, Francisco!
# Olá, Francisco!


# ============================================================
# 2. PARÂMETROS E ARGUMENTOS
# ============================================================
#
# Parâmetro é o nome declarado na definição da função.
# Argumento é o valor fornecido na chamada.
#
# No exemplo:
#
# nome é um parâmetro.
# 'Francisco' é um argumento.


def saudar(nome):
    print(f'Olá, {nome}!')


saudar('Francisco')
saudar('Ana')

# Resultado esperado:
# Olá, Francisco!
# Olá, Ana!


# Podemos receber vários parâmetros.

def apresentar(nome, idade):
    print(f'{nome} tem {idade} anos.')


apresentar('Francisco', 18)

# Resultado esperado:
# Francisco tem 18 anos.


# ============================================================
# 3. ARGUMENTOS POSICIONAIS E NOMEADOS
# ============================================================
#
# Argumentos posicionais são associados pela ordem.
#
# Argumentos nomeados indicam explicitamente o parâmetro
# que deve receber cada valor.


def descrever_produto(nome, preco):
    print(f'{nome} custa R$ {preco:.2f}')


# Argumentos posicionais.
descrever_produto('Caderno', 15)

# Argumentos nomeados, em outra ordem.
descrever_produto(preco=20, nome='Livro')

# Mistura permitida: posicionais antes dos nomeados.
descrever_produto('Caneta', preco=3)

# Resultado esperado:
# Caderno custa R$ 15.00
# Livro custa R$ 20.00
# Caneta custa R$ 3.00
#
# Nas chamadas comuns, coloque argumentos posicionais
# antes dos argumentos nomeados.


# ============================================================
# 4. RETURN — DEVOLVER UM RESULTADO
# ============================================================
#
# return encerra a chamada da função e devolve um valor.
# Quem chamou pode guardar esse valor, imprimi-lo
# ou usá-lo em outra operação.


def dobrar(numero):
    return numero * 2


resultado = dobrar(5)

print(resultado)
print(resultado + 3)

# Resultado esperado:
# 10
# 13


# Também podemos usar o retorno diretamente.

print(dobrar(8))

# Resultado esperado:
# 16


# ============================================================
# 5. PRINT E RETURN
# ============================================================
#
# print() exibe uma informação.
# return entrega um resultado ao código chamador.
#
# Uma função pode usar os dois, conforme sua finalidade.


# Exemplo 1 — A função imprime e chega ao fim.
# Ao chegar ao fim sem return, ela retorna None.

def mostrar_dobro(numero):
    print(numero * 2)


resultado = mostrar_dobro(5)
print(resultado)

# Resultado esperado:
# 10
# None


# Exemplo 2 — A função retorna e a chamada externa imprime.

def calcular_dobro(numero):
    return numero * 2


resultado = calcular_dobro(5)
print(resultado)

# Resultado esperado:
# 10


# ============================================================
# 6. RETURN ENCERRA A FUNÇÃO
# ============================================================
#
# As instruções posteriores a um return executado
# não são alcançadas naquela chamada.


def verificar_numero(numero):
    if numero < 0:
        return 'Negativo'

    if numero == 0:
        return 'Zero'

    return 'Positivo'


print(verificar_numero(-3))
print(verificar_numero(0))
print(verificar_numero(5))

# Resultado esperado:
# Negativo
# Zero
# Positivo


# return sem um valor devolve None.

def avisar(texto):
    if texto == '':
        return

    print(texto)


resultado = avisar('')
print(resultado)

# Resultado esperado:
# None


# ============================================================
# 7. PARÂMETROS COM VALORES PADRÃO
# ============================================================
#
# Um valor padrão é usado quando o argumento correspondente
# é omitido.
#
# Na definição comum, os parâmetros obrigatórios vêm
# antes dos parâmetros com valores padrão.


def saudacao(nome, mensagem='Bom dia'):
    return f'{mensagem}, {nome}!'


print(saudacao('Francisco'))
print(saudacao('Ana', 'Boa tarde'))
print(saudacao('Pedro', mensagem='Boa noite'))

# Resultado esperado:
# Bom dia, Francisco!
# Boa tarde, Ana!
# Boa noite, Pedro!


# ============================================================
# 8. RETORNAR VÁRIOS VALORES
# ============================================================
#
# return valor1, valor2 cria uma tupla com os resultados.
# Podemos guardar a tupla inteira ou desempacotá-la.


def analisar_numeros(a, b):
    soma = a + b
    produto = a * b

    return soma, produto


resultado = analisar_numeros(3, 4)
print(resultado)

soma, produto = analisar_numeros(3, 4)

print(f'Soma: {soma}')
print(f'Produto: {produto}')

# Resultado esperado:
# (7, 12)
# Soma: 7
# Produto: 12


# ============================================================
# 9. VARIÁVEIS LOCAIS E ESCOPO
# ============================================================
#
# Os parâmetros e as variáveis criadas dentro de uma função
# normalmente pertencem ao escopo local daquela chamada.
#
# Uma variável local pode ter o mesmo nome de uma variável
# externa. Uma atribuição local não altera essa variável externa.


valor = 10


def calcular_valor():
    valor = 20
    return valor


print(calcular_valor())
print(valor)

# Resultado esperado:
# 20
# 10


# Uma função pode ler uma variável do módulo.
# Para dependências explícitas, podemos recebê-la por parâmetro.

taxa = 0.1


def calcular_taxa(preco, percentual):
    return preco * percentual


print(calcular_taxa(100, taxa))

# Resultado esperado:
# 10.0


# ============================================================
# 10. GLOBAL — REATRIBUIR UMA VARIÁVEL DO MÓDULO
# ============================================================
#
# global informa que um nome se refere à variável do módulo.
# Isso permite reatribuí-la dentro da função.
#
# Esse recurso cria uma dependência de estado externo.
# Quando possível, prefira receber e retornar os valores.


contador = 0


def incrementar_contador():
    global contador
    contador += 1


incrementar_contador()
incrementar_contador()

print(contador)

# Resultado esperado:
# 2


# Alternativa com entrada e retorno explícitos.

def incrementar(valor):
    return valor + 1


contador = 0
contador = incrementar(contador)

print(contador)

# Resultado esperado:
# 1


# ============================================================
# 11. LISTAS E DICIONÁRIOS COMO ARGUMENTOS
# ============================================================
#
# Os parâmetros recebem referências aos objetos fornecidos.
# Se a função modificar um objeto mutável, como uma lista,
# a alteração poderá ser vista por quem chamou.


def adicionar_nota(notas, nova_nota):
    notas.append(nova_nota)


notas = [8, 7]
adicionar_nota(notas, 9)

print(notas)

# Resultado esperado:
# [8, 7, 9]


# Para produzir uma lista independente neste exemplo,
# podemos copiar a lista antes de modificá-la.

def criar_lista_com_nota(notas, nova_nota):
    novas_notas = notas.copy()
    novas_notas.append(nova_nota)
    return novas_notas


originais = [8, 7]
atualizadas = criar_lista_com_nota(originais, 10)

print(originais)
print(atualizadas)

# Resultado esperado:
# [8, 7]
# [8, 7, 10]


# Reatribuir o parâmetro aponta o nome local para outro objeto.

def substituir_lista(lista):
    lista = [100, 200]
    return lista


numeros = [1, 2]
nova_lista = substituir_lista(numeros)

print(numeros)
print(nova_lista)

# Resultado esperado:
# [1, 2]
# [100, 200]


# ============================================================
# 12. CUIDADO COM VALORES PADRÃO MUTÁVEIS
# ============================================================
#
# Valores padrão são avaliados quando a definição da função
# é executada.
#
# Uma lista usada como padrão pode ser compartilhada
# por diferentes chamadas.


def acumular_item(item, itens=[]):
    itens.append(item)
    return itens


print(acumular_item('maçã'))
print(acumular_item('uva'))

# Resultado esperado:
# ['maçã']
# ['maçã', 'uva']
#
# A segunda chamada reutilizou a mesma lista padrão.


# Uma forma habitual de evitar esse compartilhamento
# é usar None e criar a lista dentro da função.

def adicionar_item(item, itens=None):
    if itens is None:
        itens = []

    itens.append(item)
    return itens


print(adicionar_item('maçã'))
print(adicionar_item('uva'))

# Resultado esperado:
# ['maçã']
# ['uva']


# ============================================================
# 13. *ARGS — RECEBER VÁRIOS ARGUMENTOS POSICIONAIS
# ============================================================
#
# *args reúne os argumentos posicionais adicionais em uma tupla.
# O nome args é uma convenção. O asterisco define o comportamento.


def somar_todos(*numeros):
    return sum(numeros)


print(somar_todos(2, 3))
print(somar_todos(2, 3, 4, 5))
print(somar_todos())

# Resultado esperado:
# 5
# 14
# 0


# Exemplo mostrando a tupla recebida.

def mostrar_argumentos(*args):
    print(args)


mostrar_argumentos('Python', 18, True)

# Resultado esperado:
# ('Python', 18, True)


# ============================================================
# 14. **KWARGS — RECEBER VÁRIOS ARGUMENTOS NOMEADOS
# ============================================================
#
# **kwargs reúne os argumentos nomeados adicionais
# em um dicionário.
#
# O nome kwargs é uma convenção.
# Os dois asteriscos definem o comportamento.


def mostrar_dados(**dados):
    for chave, valor in dados.items():
        print(f'{chave} = {valor}')


mostrar_dados(nome='Francisco', idade=18, curso='Computação')

# Resultado esperado:
# nome = Francisco
# idade = 18
# curso = Computação


# ============================================================
# 15. DESEMPACOTAR ARGUMENTOS NA CHAMADA
# ============================================================
#
# Na chamada, * distribui os elementos de um iterável
# como argumentos posicionais.
#
# ** distribui os pares de um mapeamento, como um dicionário,
# como argumentos nomeados. As chaves devem ser strings
# e precisam ser compatíveis com os parâmetros da função.


def apresentar_pessoa(nome, idade):
    return f'{nome} tem {idade} anos.'


pessoa = ('Francisco', 18)

print(apresentar_pessoa(*pessoa))

# Resultado esperado:
# Francisco tem 18 anos.


dados = {
    'nome': 'Ana',
    'idade': 20
}

print(apresentar_pessoa(**dados))

# Resultado esperado:
# Ana tem 20 anos.


# ============================================================
# 16. PARÂMETROS EXCLUSIVAMENTE NOMEADOS
# ============================================================
#
# Parâmetros após um * isolado devem ser fornecidos pelo nome.
# Isso pode tornar uma chamada mais explícita.


def calcular_preco(preco, *, desconto=0):
    return preco * (1 - desconto)


print(calcular_preco(100, desconto=0.2))

# Resultado esperado:
# 80.0


try:
    calcular_preco(100, 0.2)
except TypeError:
    print('O desconto deve ser informado pelo nome.')

# Resultado esperado:
# O desconto deve ser informado pelo nome.


# ============================================================
# 17. PARÂMETROS EXCLUSIVAMENTE POSICIONAIS
# ============================================================
#
# Parâmetros antes de / devem ser fornecidos por posição.


def dividir(a, b, /):
    return a / b


print(dividir(10, 2))

# Resultado esperado:
# 5.0


try:
    dividir(a=10, b=2)
except TypeError:
    print('Os argumentos devem ser informados por posição.')

# Resultado esperado:
# Os argumentos devem ser informados por posição.


# ============================================================
# 18. DOCSTRINGS — DOCUMENTAR UMA FUNÇÃO
# ============================================================
#
# Uma string como primeira instrução do corpo da função
# é sua docstring.
#
# Ela descreve a finalidade e o uso da função.
# Podemos consultá-la por __doc__ ou help().


def calcular_area(largura, altura):
    """Retorna a área de um retângulo."""
    return largura * altura


print(calcular_area.__doc__)
print(calcular_area(5, 3))

# Resultado esperado:
# Retorna a área de um retângulo.
# 15


# ============================================================
# 19. ANOTAÇÕES DE TIPO
# ============================================================
#
# Anotações indicam os tipos esperados dos parâmetros
# e do retorno.
#
# Ferramentas de análise e editores podem utilizá-las.
# O Python não impõe esses tipos automaticamente.


def somar(a: float, b: float) -> float:
    return a + b


print(somar(2.5, 3.0))
print(somar('Py', 'thon'))

# Resultado esperado:
# 5.5
# Python
#
# A chamada com strings funciona porque o operador +
# aceita concatená-las, apesar das anotações numéricas.


# ============================================================
# 20. FUNÇÕES CHAMANDO OUTRAS FUNÇÕES
# ============================================================
#
# Podemos dividir um problema em tarefas menores
# e combinar suas funções.


def calcular_media(notas):
    if not notas:
        raise ValueError('Informe pelo menos uma nota.')

    return sum(notas) / len(notas)


def classificar_media(media):
    if media >= 7:
        return 'Aprovado'

    if media >= 5:
        return 'Recuperação'

    return 'Reprovado'


def analisar_aluno(nome, notas):
    media = calcular_media(notas)
    situacao = classificar_media(media)

    return f'{nome}: média {media:.1f}, situação {situacao}'


print(analisar_aluno('Francisco', [8, 6, 7]))

# Resultado esperado:
# Francisco: média 7.0, situação Aprovado


# ============================================================
# 21. FUNÇÕES COMO VALORES
# ============================================================
#
# Uma função pode ser atribuída a uma variável
# e passada como argumento para outra função.
#
# Referenciar o nome da função permite obter o objeto função.
# Acrescentar () realiza a chamada.


def dobrar_valor(numero):
    return numero * 2


operacao = dobrar_valor

print(operacao(5))

# Resultado esperado:
# 10


def aplicar_operacao(numero, funcao):
    return funcao(numero)


print(aplicar_operacao(7, dobrar_valor))

# Resultado esperado:
# 14


# ============================================================
# 22. LAMBDA — FUNÇÃO COM UMA EXPRESSÃO
# ============================================================
#
# lambda cria uma função cujo corpo é uma única expressão.
# O resultado da expressão é retornado automaticamente.
#
# É comum em argumentos de funções como sorted().


alunos = [
    {'nome': 'Ana', 'nota': 9},
    {'nome': 'Pedro', 'nota': 6},
    {'nome': 'Francisco', 'nota': 8}
]

ordenados = sorted(alunos, key=lambda aluno: aluno['nota'])

for aluno in ordenados:
    print(f'{aluno["nome"]}: {aluno["nota"]}')

# Resultado esperado:
# Pedro: 6
# Francisco: 8
# Ana: 9


# ============================================================
# 23. RECURSÃO — UMA FUNÇÃO CHAMANDO A SI MESMA
# ============================================================
#
# Uma função recursiva resolve um problema usando
# chamadas de si mesma.
#
# Ela precisa de uma condição de parada e de chamadas
# que avancem em direção a essa condição.
#
# O exemplo espera um inteiro maior ou igual a zero.


def fatorial(numero):
    if numero < 0:
        raise ValueError('O número deve ser maior ou igual a zero.')

    if numero <= 1:
        return 1

    return numero * fatorial(numero - 1)


print(fatorial(0))
print(fatorial(4))

# Resultado esperado:
# 1
# 24
#
# Para fatorial(4), o cálculo corresponde a:
# 4 * 3 * 2 * 1 = 24
#
# Python limita a profundidade das chamadas recursivas.
# Uma recursão muito profunda pode gerar RecursionError.


# ============================================================
# 24. ERROS COMUNS AO CHAMAR FUNÇÕES
# ============================================================


# Exemplo 1 — Omitir um argumento obrigatório.

def multiplicar(a, b):
    return a * b


try:
    multiplicar(3)
except TypeError:
    print('É necessário informar os dois argumentos.')

# Resultado esperado:
# É necessário informar os dois argumentos.


# Exemplo 2 — Fornecer o mesmo parâmetro duas vezes.

try:
    multiplicar(3, a=4, b=5)
except TypeError:
    print('O parâmetro a recebeu valores duplicados.')

# Resultado esperado:
# O parâmetro a recebeu valores duplicados.


# Exemplo 3 — Esquecer o return.

def soma_sem_retorno(a, b):
    resultado = a + b


print(soma_sem_retorno(2, 3))

# Resultado esperado:
# None


# ============================================================
# 25. EXEMPLO INTEGRADO — RESUMO DAS NOTAS
# ============================================================
#
# A função recebe uma lista ou tupla de notas numéricas.
# Valida os dados e retorna um dicionário com os resultados.
#
# Neste exemplo, assumimos que os elementos são números.


def resumir_notas(notas):
    """Retorna quantidade, média, maior e menor nota."""

    if not notas:
        raise ValueError('A sequência de notas está vazia.')

    for nota in notas:
        if not 0 <= nota <= 10:
            raise ValueError('Cada nota deve estar entre 0 e 10.')

    return {
        'quantidade': len(notas),
        'media': sum(notas) / len(notas),
        'maior': max(notas),
        'menor': min(notas)
    }


try:
    resumo = resumir_notas([8, 6, 10])
except ValueError as erro:
    print(f'Erro: {erro}')
else:
    print(f'Quantidade: {resumo["quantidade"]}')
    print(f'Média: {resumo["media"]:.1f}')
    print(f'Maior nota: {resumo["maior"]}')
    print(f'Menor nota: {resumo["menor"]}')

# Resultado esperado:
# Quantidade: 3
# Média: 8.0
# Maior nota: 10
# Menor nota: 6