# ============================================================
# TRATAMENTO DE ERROS EM PYTHON
# ============================================================
#
# Durante a execução, algumas operações podem falhar.
#
# Exemplos:
#
# - Converter "abc" para um número.
# - Dividir um número por zero.
# - Acessar uma posição inexistente de uma lista.
# - Consultar uma chave ausente de um dicionário.
#
# Essas falhas podem gerar EXCEÇÕES.
#
# Sem tratamento, uma exceção interrompe o fluxo normal
# e procura um tratador. Se nenhum for encontrado,
# o programa termina exibindo a mensagem de erro.
#
# Usamos try e except para tratar exceções e definir
# como o programa deve reagir.
#
# Os exemplos abaixo podem ser executados em sequência.
# Nos exemplos com input(), as notas mostram uma possível
# execução, incluindo os valores digitados pelo usuário.


# ============================================================
# 1. ERRO DE SINTAXE E EXCEÇÃO DURANTE A EXECUÇÃO
# ============================================================
#
# Um erro de sintaxe ocorre quando o código não segue
# as regras de escrita da linguagem.
#
# Exemplo incorreto, mantido como comentário:
#
# if True
#     print('Olá')
#
# Erro esperado:
# SyntaxError: expected ':'
#
# Nesse caso, falta o sinal de dois-pontos após True.
# A mensagem exata pode variar conforme a versão do Python.
#
# Um erro de sintaxe no próprio arquivo impede sua execução.
# Colocar esse trecho dentro de try não resolve a sintaxe.
#
# Já uma exceção durante a execução acontece em uma
# instrução sintaticamente válida, como int('abc').


# ============================================================
# 2. PRINCIPAIS TIPOS DE EXCEÇÃO
# ============================================================
#
# ValueError
# O tipo do argumento é aceito, mas seu valor é inadequado.
# Exemplo: int('abc').
#
# TypeError
# Uma operação recebe um tipo incompatível.
# Exemplo: '10' + 5.
#
# ZeroDivisionError
# Ocorre ao dividir por zero.
# Exemplo: 10 / 0.
#
# IndexError
# Ocorre ao acessar um índice inexistente de uma sequência.
# Exemplo: [10, 20][5].
#
# KeyError
# Ocorre ao consultar uma chave ausente em um dicionário.
# Exemplo: {'nome': 'Ana'}['idade'].
#
# NameError
# Ocorre ao usar um nome que não está definido.
# Exemplo: print(variavel_inexistente).
#
# FileNotFoundError
# Ocorre quando um arquivo ou diretório necessário não existe.
#
# AttributeError
# Ocorre ao acessar um atributo ou método inexistente.
# Exemplo: 'texto'.append('a').
#
# Os exemplos acima estão em comentários para não interromper
# a execução deste resumo.


# ============================================================
# 3. TRY E EXCEPT — ESTRUTURA BÁSICA
# ============================================================
#
# try contém a operação que pode gerar uma exceção.
#
# except define o que fazer caso ocorra uma exceção
# do tipo indicado.
#
# Quando uma exceção ocorre, o restante do try é pulado.
# Se um except compatível for encontrado, ele executa.
# Depois, o programa continua após a estrutura.


try:
    numero = int('abc')
    print('Conversão concluída.')
except ValueError:
    print('Não foi possível converter o texto para inteiro.')

print('O programa continuou.')

# Resultado esperado:
# Não foi possível converter o texto para inteiro.
# O programa continuou.
#
# "Conversão concluída." não aparece, porque a conversão falhou.


# ============================================================
# 4. QUANDO NENHUMA EXCEÇÃO OCORRE
# ============================================================
#
# Se o try terminar normalmente, o except é ignorado.


try:
    numero = int('25')
    print(f'Número convertido: {numero}')
except ValueError:
    print('Digite um número inteiro válido.')

# Resultado esperado:
# Número convertido: 25


# ============================================================
# 5. TRATAR ENTRADAS DO USUÁRIO
# ============================================================
#
# input() retorna uma string.
# A conversão para int ou float pode gerar ValueError.


try:
    idade = int(input('Informe sua idade: '))
except ValueError:
    print('A idade deve ser um número inteiro.')
else:
    print(f'Idade informada: {idade}')

# Exemplo de execução, digitando dezoito:
# Informe sua idade: dezoito
# A idade deve ser um número inteiro.
#
# Outra execução possível, digitando 18:
# Informe sua idade: 18
# Idade informada: 18
#
# O funcionamento de else será detalhado mais adiante.


# ============================================================
# 6. TRATAR DIFERENTES EXCEÇÕES SEPARADAMENTE
# ============================================================
#
# Um try pode ter vários except.
# Cada um oferece uma resposta para um tipo de falha.
#
# Apenas o primeiro except compatível é executado.


def dividir_textos(texto_a, texto_b):
    try:
        a = float(texto_a)
        b = float(texto_b)
        resultado = a / b
    except ValueError:
        print('Os dois valores devem representar números.')
    except ZeroDivisionError:
        print('O divisor deve ser diferente de zero.')
    else:
        print(f'Resultado: {resultado}')


dividir_textos('10', '2')
dividir_textos('abc', '2')
dividir_textos('10', '0')

# Resultado esperado:
# Resultado: 5.0
# Os dois valores devem representar números.
# O divisor deve ser diferente de zero.


# ============================================================
# 7. AGRUPAR EXCEÇÕES NO MESMO EXCEPT
# ============================================================
#
# Quando diferentes exceções devem receber o mesmo tratamento,
# podemos agrupá-las em uma tupla após except.


def converter_e_dividir(valor):
    try:
        resultado = 10 / float(valor)
    except (ValueError, TypeError, ZeroDivisionError):
        print('Valor inadequado para esta operação.')
    else:
        print(f'Resultado: {resultado}')


converter_e_dividir('abc')  # ValueError
converter_e_dividir(None)   # TypeError
converter_e_dividir('0')    # ZeroDivisionError
converter_e_dividir('2')    # Operação bem-sucedida

# Resultado esperado:
# Valor inadequado para esta operação.
# Valor inadequado para esta operação.
# Valor inadequado para esta operação.
# Resultado: 5.0


# ============================================================
# 8. AS — ACESSAR A EXCEÇÃO CAPTURADA
# ============================================================
#
# except TypeError as erro guarda temporariamente
# a exceção na variável escolhida.
#
# Podemos consultar sua mensagem ou seu tipo.


try:
    resultado = 10 / 0
except ZeroDivisionError as erro:
    print(f'Tipo: {type(erro).__name__}')
    print(f'Detalhe: {erro}')

# Resultado esperado:
# Tipo: ZeroDivisionError
# Detalhe: division by zero
#
# Mensagens internas podem variar conforme a operação
# e a versão do Python.


# ============================================================
# 9. ELSE — EXECUTAR QUANDO O TRY TERMINAR SEM EXCEÇÃO
# ============================================================
#
# else contém o que deve acontecer se o try terminar
# normalmente.
#
# Ajuda a manter dentro do try apenas as operações
# cujas exceções pretendemos tratar.
#
# Uma exceção gerada no else não é capturada pelos except
# da mesma estrutura.


try:
    numero = int('12')
except ValueError:
    print('Conversão inválida.')
else:
    print('Conversão bem-sucedida.')
    print(f'Dobro: {numero * 2}')

# Resultado esperado:
# Conversão bem-sucedida.
# Dobro: 24


# ============================================================
# 10. FINALLY — EXECUTAR AO SAIR DA ESTRUTURA
# ============================================================
#
# finally executa ao sair da estrutura, tanto no sucesso
# quanto quando ocorre uma exceção.
#
# É usado principalmente para liberar recursos.
# Também executa antes de uma saída por return.
#
# Se uma exceção não for tratada, finally executa e,
# em seguida, a exceção continua se propagando.


# Exemplo 1 — Operação bem-sucedida.

try:
    resultado = 10 / 2
except ZeroDivisionError:
    print('Divisão por zero.')
else:
    print(f'Resultado: {resultado}')
finally:
    print('Tentativa encerrada.')

# Resultado esperado:
# Resultado: 5.0
# Tentativa encerrada.


# Exemplo 2 — Operação que gera uma exceção tratada.

try:
    resultado = 10 / 0
except ZeroDivisionError:
    print('Divisão por zero.')
else:
    print(f'Resultado: {resultado}')
finally:
    print('Tentativa encerrada.')

# Resultado esperado:
# Divisão por zero.
# Tentativa encerrada.
#
# Evite return dentro de finally, pois ele pode substituir
# outro retorno ou impedir a propagação de uma exceção.


# ============================================================
# 11. REPETIR UMA ENTRADA ATÉ ELA SER VÁLIDA
# ============================================================
#
# try e except podem ser usados dentro de while.
# Assim, o programa permite uma nova tentativa após a falha.
#
# Uma conversão válida ainda pode produzir um valor
# fora das regras do programa. Por isso também verificamos
# o intervalo permitido.


while True:
    try:
        nota = float(input('Digite uma nota de 0 a 10: '))
    except ValueError:
        print('Digite um número. Use ponto para os decimais.')
        continue

    if 0 <= nota <= 10:
        break

    print('A nota precisa estar entre 0 e 10.')

print(f'Nota registrada: {nota}')

# Exemplo de execução:
# Digite uma nota de 0 a 10: oito
# Digite um número. Use ponto para os decimais.
# Digite uma nota de 0 a 10: 12
# A nota precisa estar entre 0 e 10.
# Digite uma nota de 0 a 10: 8.5
# Nota registrada: 8.5
#
# continue volta para a próxima repetição após a conversão falhar.
# break encerra o laço quando a nota é aceita.


# ============================================================
# 12. RAISE — GERAR UMA EXCEÇÃO
# ============================================================
#
# raise permite sinalizar uma situação inválida.
# É útil para uma função comunicar que não consegue
# realizar sua operação com os dados recebidos.


def calcular_media(notas):
    if len(notas) == 0:
        raise ValueError('A lista de notas está vazia.')

    return sum(notas) / len(notas)


print(calcular_media([8, 6, 10]))

try:
    print(calcular_media([]))
except ValueError as erro:
    print(f'Erro: {erro}')

# Resultado esperado:
# 8.0
# Erro: A lista de notas está vazia.
#
# A função sinaliza a falha.
# O código que chama a função decide como tratá-la.


# ============================================================
# 13. PROPAGAÇÃO DE EXCEÇÕES ENTRE FUNÇÕES
# ============================================================
#
# Uma função pode gerar uma exceção sem tratá-la internamente.
# Quem chamou essa função pode capturá-la com try e except.


def converter_idade(texto):
    return int(texto)


try:
    idade = converter_idade('dezoito')
except ValueError:
    print('Não foi possível obter a idade.')

# Resultado esperado:
# Não foi possível obter a idade.


# ============================================================
# 14. ORDEM DOS EXCEPT E EXCEPTION
# ============================================================
#
# Exception é uma classe que abrange a maioria das exceções
# comuns dos programas.
#
# Um except Exception pode capturar falhas de diferentes tipos.
# Prefira os tipos específicos quando souber quais tratar.
#
# Os except mais específicos devem vir antes dos mais gerais.
# Apenas o primeiro compatível será executado.


try:
    numero = int('abc')
except ValueError:
    print('Falha específica na conversão.')
except Exception:
    print('Ocorreu outra falha.')

# Resultado esperado:
# Falha específica na conversão.
#
# Evite except sem indicar um tipo.
# Ele também captura sinais como KeyboardInterrupt,
# normalmente gerado quando o usuário pressiona Ctrl+C.


# ============================================================
# 15. TRATAR INDEXERROR E KEYERROR
# ============================================================


# Exemplo 1 — Índice inexistente de uma lista.

frutas = ['maçã', 'uva']

try:
    print(frutas[5])
except IndexError:
    print('Essa posição não existe na lista.')

# Resultado esperado:
# Essa posição não existe na lista.


# Exemplo 2 — Chave ausente de um dicionário.

aluno = {'nome': 'Francisco'}

try:
    print(aluno['idade'])
except KeyError:
    print('A idade não foi cadastrada.')

# Resultado esperado:
# A idade não foi cadastrada.


# Quando uma ausência é esperada, podemos usar get()
# para fornecer um valor padrão.

print(aluno.get('idade', 'Idade não informada'))

# Resultado esperado:
# Idade não informada


# ============================================================
# 16. WITH E LIBERAÇÃO DE RECURSOS
# ============================================================
#
# with gerencia a entrada e a saída de um contexto.
# Ao abrir arquivos, permite que sejam fechados ao sair
# do bloco, inclusive quando uma exceção ocorre.
#
# O with usado para arquivos não trata sozinho as exceções.
# Podemos combiná-lo com try e except.
#
# Aqui usamos StringIO, que funciona como um arquivo de texto
# em memória. Este exemplo não cria arquivos no computador.


from io import StringIO

arquivo = StringIO('Olá, Francisco!')

try:
    with arquivo:
        print(arquivo.read())
        raise ValueError('Falha de demonstração.')
except ValueError as erro:
    print(erro)

print(f'Arquivo fechado: {arquivo.closed}')

# Resultado esperado:
# Olá, Francisco!
# Falha de demonstração.
# Arquivo fechado: True


# ============================================================
# 17. RELANÇAR UMA EXCEÇÃO
# ============================================================
#
# Dentro de except, raise sem argumentos relança
# a exceção que está sendo tratada.
#
# Isso permite registrar uma informação e deixar
# o código chamador decidir como reagir.


def converter_numero(texto):
    try:
        return int(texto)
    except ValueError:
        print('A função encontrou uma falha na conversão.')
        raise


try:
    converter_numero('abc')
except ValueError:
    print('O código chamador tratou a falha.')

# Resultado esperado:
# A função encontrou uma falha na conversão.
# O código chamador tratou a falha.


# ============================================================
# 18. CRIAR UMA EXCEÇÃO PERSONALIZADA
# ============================================================
#
# Podemos criar um tipo de exceção para representar
# uma falha específica do programa.
#
# Para começar, basta criar uma classe que herde de Exception.
# pass deixa o corpo da classe sem comportamento adicional.


class SaldoInsuficienteError(Exception):
    pass


def sacar(saldo, valor):
    if valor <= 0:
        raise ValueError('O saque deve ser positivo.')

    if valor > saldo:
        raise SaldoInsuficienteError('Saldo insuficiente para o saque.')

    return saldo - valor


try:
    saldo_final = sacar(100, 150)
except ValueError as erro:
    print(erro)
except SaldoInsuficienteError as erro:
    print(erro)
else:
    print(f'Saldo final: {saldo_final}')

# Resultado esperado:
# Saldo insuficiente para o saque.


# ============================================================
# 19. ASSERT — VERIFICAR UMA SUPOSIÇÃO INTERNA
# ============================================================
#
# assert gera AssertionError quando sua condição é falsa.
# Serve para verificar suposições durante o desenvolvimento.
#
# As verificações assert podem ser desativadas pelo modo
# otimizado do Python. Para validar entradas do usuário,
# use condições e raise.


def calcular_dobro(numero):
    resultado = numero * 2
    assert resultado == numero + numero, 'Cálculo inconsistente.'
    return resultado


print(calcular_dobro(5))

# Resultado esperado:
# 10


# Exemplo de assert que falha, com tratamento.

try:
    assert 2 + 2 == 5, 'A soma deveria ser 4.'
except AssertionError as erro:
    print(erro)

# Resultado esperado na execução normal, sem otimização:
# A soma deveria ser 4.


# ============================================================
# 20. CUIDADOS PRINCIPAIS
# ============================================================
#
# - Capture os tipos de exceção que você sabe tratar.
#
# - Mantenha o try focado nas operações que podem falhar.
#
# - Informe ao usuário o que ele pode corrigir.
#
# - Uma entrada convertida para número ainda pode precisar
#   de validação, como verificar se uma nota está entre 0 e 10.
#
# - Não ignore exceções com except: pass sem uma razão clara.
#   Isso pode esconder falhas importantes.
#
# - Depois de uma falha, confira se as variáveis necessárias
#   realmente receberam valores antes de utilizá-las.
#
# - Use else para continuar uma operação que teve sucesso.
#
# - Use finally ou um gerenciador de contexto com with
#   quando precisar liberar recursos.