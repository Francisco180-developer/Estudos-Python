def resultado_aluno(relatorio):
    d_n = {}
    notas = []
    while True:
        try:
            nome = input('Nome do aluno: ')
        except ValueError:
            print('Insira um nome válido.')
            continue
        d_n['Nome'] = nome
        for i in range(1, 8):
            while True:
                try:
                    nota = float(input(f'Informe a nota da {i}ª prova: '))
                except ValueError:
                    print('Digite um número válido, como 8 ou 8.5.')
                    continue
                notas.append(nota)
                break
                    
        
        
        