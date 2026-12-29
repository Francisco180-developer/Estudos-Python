import random

def sorteio():
    sorteado = random.randint(1, 100) 
    tentativas = 0
    while True:
        try:
            numero = int(input('Um número de 0 a 100 foi sorteado, chute o número e eu darei dicas com base na sua resposta até você aceitar. '))
            if numero < 1 or numero > 100:
                print('Digite um número válido')
                continue
        except ValueError:
            print('Digite um número válido')
            continue

        tentativas += 1

        if numero > sorteado:
            print('O número é maior que o sorteado.')
            continue
        elif numero < sorteado:
            print('O número é menor que o sorteado.')
            continue
        else:
            print(f'O número é {numero}, parabéns, você acertou em {tentativas} tentativas!')
            break

sorteio()    
#só não soube fazer a contagem do except nn valer 
