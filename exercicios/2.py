def situacao (nota):
    resultado = ''
    if nota >= 6:
        resultado = 'Aprovado'
    elif nota < 6 and nota >= 4:
            resultado = 'Recuperação'
    else:
         resultado = 'Reprovado'
    return resultado

def media (lista):
     soma = 0
     for i in lista:
          soma += i
     return soma / len(lista)

def maior_valor (lista):
     teto = 0
     for i in lista:
          if i > teto:
               teto = i
     return teto

