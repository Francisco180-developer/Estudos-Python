def pedir_nota():
    while True:
        try:
            pergunta = float(input('Informe sua nota: '))

        except ValueError:
            print('Nota inválida.')
            continue
        if pergunta <= 10 and pergunta >= 0:
            return pergunta
        else:
            print('Nota inválida.')

print(pedir_nota())
    