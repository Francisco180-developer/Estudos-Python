import json
from urllib.request import urlopen
from urllib.error import URLError

def endereco():
    while True:
        cep = input('Digite seu cep: ').strip()
        if len(cep) !=8 or not cep.isdigit():
            print('Digite um cep válido, com 8 números e sem nenhuma letra ou caractere special')
            continue
        break        
       
    url = f'https://viacep.com.br/ws/{cep}/json/'
        
    try:
        with urlopen(url) as resposta:
            texto = resposta.read().decode('utf-8')
    except URLError:
        return 'Não consegui conectar. Verifique sua internet'

    dados = json.loads(texto)

    if "erro" in dados:
        return 'CEP não encontrado'

    return f'CEP: {dados["cep"]}\nLogradouro: {dados["logradouro"]}\nBairro: {dados["bairro"]}\nLocalidade: {dados["localidade"]}\nUF: {dados["uf"]}'

print(endereco())
            

        