notas = {
    "Ana": 8, 
    "Bruno": 5, 
    "Carla": 9, 
    "Diego": 4, 
    "Elisa": 7
    }

soma = 0
reprovados = []
aprovados = []
menor = 10
nome_menor = ""

for nota in notas.values():
    soma += nota

media_turma = soma / len(notas)

for nome, nota in notas.items():
    if nota < 6:
        reprovados.append(nome)
    else:
        aprovados.append(nome)
        
for nome, nota in notas.items():
    if nota < menor:
        menor = nota
        nome_menor = nome

print(f'Média da turma: {media_turma}')
print(f'Alunos aprovados: {aprovados}')
print(f'Alunos reprovados: {reprovados}')
print(f'Menor nota: {nome_menor} ({menor})')










