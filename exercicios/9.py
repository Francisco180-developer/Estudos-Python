filmes = [
    {"titulo": "Interestelar", "ano": 2014, "notas": [9, 10, 8]},
    {"titulo": "Matrix", "ano": 1999, "notas": [8, 9]},
    {"titulo": "Shrek", "ano": 2001, "notas": [10, 9]}
]

def mostrar():
    for filme in filmes:
        media = sum(filme["notas"]) / len(filme["notas"])
        print(f'{filme["titulo"]} ({filme["ano"]}) - média {media:.1f}')

def buscar(titulo):
    for filme in filmes:
        if filme["titulo"] == titulo:
            return filme
    return None

#esse código funciona sem considerar possíveis adversidades, estou penando para achar um caminho que trate elas
def avaliar():

    mostrar()

    filme = buscar(input('Escolha um dos filmes acima para dar uma nota: ').strip().capitalize())

    if filme is None:
        print('Esse filme não está no catálogo')
        return
    
    while True:

        try:
            avaliacao = float(input(f'Dê uma nota para o filme {filme["titulo"]}: '))

        except ValueError:
            print('Digite uma nota válida, de 0 a 10')
            continue

        if avaliacao < 0 or avaliacao > 10:
            print('A nota deve ser de 0 a 10')  
            continue

        break

    filme["notas"].append(avaliacao)

    nova_media =  (sum(filme["notas"]) / len(filme["notas"]))

    print(f'A nova média do filme {filme["titulo"]} é de {nova_media:.1f}')
#||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

def adicionar():
    titulo = input('Fale o filme que deseja adicionar: ').strip().capitalize()

    if buscar(titulo) is not None:
        print('Esse filme já está no catálogo')
        return

    while True:
        try:
            ano = int(input('Informe o ano de lançamento do filme: '))
        except ValueError:
            print('Digite um ano válido, só com números')
            continue

        if ano < 1888:                      # ano do primeiro filme da história
            print('Não existiam filmes nesse ano')
            continue

        break

    while True:
        try:
            nota = float(input('Dê uma nota para o filme: '))
        except ValueError:
            print('Digite um número')
            continue

        if nota < 0 or nota > 10:           # <-- era "and"
            print('Dê uma nota de 0 a 10')
            continue

        break
        

    