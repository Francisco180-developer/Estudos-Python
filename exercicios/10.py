precos = {"Pizza": 60.0, "Refrigerante": 12.0, "Sobremesa": 18.0}

def dividir_conta():

    while True:
        produto = input('O que vocês pediram? ').strip().capitalize()
        if produto not in precos:
            print('Esse produto não está no catálogo')
            continue
        break

    while True:
        
        try:
            quantidade = int(input('Quantos? '))
            if quantidade <= 0:
                print('Digite um número positivo, inteiro e diferente de 0')
                continue
        except ValueError:
            print('Digite um número positivo, inteiro e diferente de 0')
            continue
        break

    while True:

        try:
            pessoas = int(input('Dividir entre quantas pessoas? '))
            if pessoas <= 0:
                print('Digite um número positivo, inteiro e diferente de 0')
                continue
        except ValueError:
            print('Digite um número válido.')
            continue
        break
        
    total = precos[produto] * quantidade
    print(f'Cada um paga R$ {total / pessoas:.2f}')

dividir_conta()