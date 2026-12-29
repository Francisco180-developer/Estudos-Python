import json
from urllib.request import urlopen
from urllib.error import URLError



def calendario():
    q = 0
    while True:

        try:
            ano = int(input('Informe o ano: ').strip())

            if ano < 2000 or ano > 2050:
                print('Digite um ano de 2000 a 2050')
                continue

        except ValueError:
            print('Digite um ano válido')
            continue

        break

    url = f'https://date.nager.at/api/v3/PublicHolidays/{ano}/BR'

    try:

        with urlopen(url) as resposta:
            texto = resposta.read().decode('utf-8')

    except URLError:
        print('Sem acesso à internet no momento')
        return
    
    feriados = json.loads(texto)

    for feriado in feriados:
        print(f'{feriado["date"]} - {feriado["localName"]}')
        q += 1

    print(f'Total: {q} feriados')

calendario()



# [
#   {"date": "2027-01-01", "localName": "Confraternização Universal", "global": true},
#   {"date": "2027-02-08", "localName": "Carnaval", "global": true}
# ]