import random

ganha_de = {"Pedra": "Tesoura", "Papel": "Pedra", "Tesoura": "Papel"}
opcoes = ["Pedra", "Papel", "Tesoura"]

def jogo():
    pp = 0
    pc = 0

    while pp < 3 and pc < 3:
        pessoa = input('Pedra, papel, tesouuuuura! ').strip().capitalize()

        if pessoa not in opcoes:
            print('Digite uma resposta válida')
            continue

        computador = random.choice(opcoes)
        print(f'O computador jogou {computador}')

        if pessoa == computador:
            print('Empate!')
        elif ganha_de[pessoa] == computador:
            print('Você ganhou!')
            pp += 1
        else:
            print('Você perdeu!')
            pc += 1

        print(f'{pp} x {pc}')

    if pp == 3:
        print('Você venceu o jogo!')
    else:
        print('O computador venceu o jogo!')

jogo()