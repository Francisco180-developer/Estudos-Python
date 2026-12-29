import json

def carregar():
    try:
        with open ('lista.json' , 'r', encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return {}



def salvar():
    with open('lista.json', 'w', encoding='utf-8') as arquivo:
        json.dump(itens, arquivo, ensure_ascii=False, indent=4)

def mostrar():
    for i, q in itens.items():
        print(f'{i}: {q}')

itens = carregar()        

def adicionar():
    while True:
        try:

            item = input('Item (ou sair): ').strip().capitalize()

            if item == 'Sair':
                break

            quantidade= int(input('Quantidade: '))

            if quantidade <= 0:
                print('Digite um número maior que zero')
                continue

            elif item in itens:
                itens[item] += quantidade
            else:
                itens[item] = quantidade

            salvar()

        except ValueError :
            print('Digite um número ou um item válido')
            

def deletar():

    while True:

        if itens == {}:
            print('O carrinho não possui nenhum item')
            return
        
        mostrar()
        
        try:

            item = input('Item que deseja ser removido (ou sair): ').strip().capitalize()
            
            if item == 'Sair':
                break

            elif item not in itens:
                print('Digite um item existente no carrinho')
                continue

            quantidade= int(input('Quantidade que deseja remover do item: '))

            if quantidade <= 0:
                print('Digite um número maior que zero')
                continue

            elif quantidade < itens[item]:
                itens[item] -= quantidade            

            else:
                del itens[item]

            salvar()

        except ValueError:
            print('Digite um número válido')


def perguntas():

    while True:
        p_1= input('Você deseja alterar seu carrinho de compras?(Sim) ou (Não): ').strip().capitalize()

        if p_1 in ['Nao', 'Não']:
            print('Ok, estarei aqui quando precisar.')
            break

        elif p_1 != 'Sim':
            print('Digite "Sim" ou "Não".')
            continue
            
        p_2 = input('Ok, você deseja adicionar ou deletar itens do carrinho?(Adicionar) ou (Deletar): ').strip().capitalize()

        if p_2 == 'Adicionar':
            adicionar()

        elif p_2 == 'Deletar':
            deletar()

        else:
            print('Digite "adicionar" ou "Deletar".')




if itens == {}:
    print('Não há nenhum item no carrinho.')
else:
    mostrar()

perguntas()










