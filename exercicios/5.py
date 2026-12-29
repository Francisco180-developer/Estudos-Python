

# with open("compras.txt", "w", encoding="utf-8") as arquivo:
#     arquivo.write("carne\n")
#     arquivo.write("frango\n")

#||||||||||||||||||||||||||||||

# lista = []
# quantidade = 0
# with open("compras.txt", "r", encoding="utf-8") as arquivo:
#     for linha in arquivo:
#         lista.append(linha.strip())

# print(lista)

# for n in range(len(lista)):
#     quantidade += 1

# print(quantidade)

#|||||||||||||||||||||||||||||



# def leitor():
#     lista = []
#     try:
#         with open('compras2.txt', 'r', encoding='utf-8') as arquivo:
#             for linha in arquivo:
#                     lista.append(linha.strip())
#             return lista
#     except FileNotFoundError:
#         pass
#     return lista

# print(leitor())
ARQUIVO = 'compras.txt'      

def adicionar_itens():
    while True:
        item = input('Digite o item que quer adicionar, caso não queira adicionar nenhum item, digite "Sair"')  

        if item == "Sair":
            break  

        with open(ARQUIVO, "a", encoding='utf-8') as arquivo:
                arquivo.write(f'{item}\n')

def leitor_itens():
     lista = []
     try:
          with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
               for linha in arquivo:
                    lista.append(linha.strip())
     except FileNotFoundError:
          pass
     return lista

compras = leitor_itens()

if len(compras) == 0:
    print('Nenhuma compra salva ainda')
else:
    print(compras)

adicionar_itens()



        

  

        
