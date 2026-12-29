contas = {"Ana": 100.0, "Bruno": 50.0}

def transferir():
    origem = input('Quem vai enviar? ').strip().capitalize()
    destino = input('Quem vai receber? ').strip().capitalize()

    if origem not in contas or destino not in contas:
        print('Conta não encontrada')
        return

    while True:
        try:

            valor = float(input('Valor: '))

            if valor > contas[origem]:
                    print('Saldo insuficiente')
                    continue 
            
            elif valor <= 0:
                    print('O valor deve ser maior que zero')
                    continue 
            
        except ValueError:
            print('Digite um número')
            continue
        contas[origem] -= valor

        break

    contas[destino] += valor
    print(contas)

transferir()