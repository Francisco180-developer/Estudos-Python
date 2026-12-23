# LISTAS — RESUMO
# São ordenadas, mutáveis e permitem valores repetidos.

# Criar
frutas = ['maçã', 'banana', 'uva']
vazia = []

# Acessar — os índices começam em zero
print(frutas[0])   # maçã
print(frutas[-1])  # uva — último elemento

# Alterar
frutas[1] = 'pera'
print(frutas)  # ['maçã', 'pera', 'uva']

# Adicionar
frutas.append('manga')    # Adiciona ao final
frutas.insert(0, 'kiwi')  # Insere na posição 0

# Remover
frutas.remove('uva')       # Remove a primeira ocorrência do valor
ultima = frutas.pop()      # Remove e retorna o último elemento
primeira = frutas.pop(0)   # Remove e retorna o elemento da posição 0

# Quantidade e operações numéricas
notas = [8, 6, 10]

print(len(notas))  # 3 — quantidade
print(sum(notas))  # 24 — soma
print(max(notas))  # 10 — maior valor
print(min(notas))  # 6 — menor valor

media = sum(notas) / len(notas)  # A lista precisa ter elementos

# Fatiar — o índice final fica de fora
numeros = [10, 20, 30, 40, 50]

print(numeros[1:4])  # [20, 30, 40]
print(numeros[:2])   # [10, 20]
print(numeros[2:])   # [30, 40, 50]

# Verificar se um valor existe
print(20 in numeros)      # True
print(60 not in numeros)  # True

# Percorrer
for numero in numeros:
    print(numero)

# Ordenar
numeros = [3, 1, 2]
numeros.sort()
print(numeros)  # [1, 2, 3]

numeros.sort(reverse=True)
print(numeros)  # [3, 2, 1]

# Copiar — cópia superficial
original = [1, 2, 3]
copia = original.copy()
copia.append(4)

print(original)  # [1, 2, 3]
print(copia)     # [1, 2, 3, 4]

# Atribuição compartilha a mesma lista
outra = original
outra.append(5)
print(original)  # [1, 2, 3, 5]

# Unir os elementos de uma lista de textos
frutas = ['maçã', 'banana', 'uva']
print(', '.join(frutas))  # maçã, banana, uva

# Esvaziar
frutas.clear()
print(frutas)  # []

# ATENÇÃO
# append() altera a lista e retorna None.
frutas.append('pera')  # Uso correto
# frutas = frutas.append('pera')  # A variável receberia None