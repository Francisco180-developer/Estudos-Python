"""
Cálculo da nota final do ENEM para o SISU.

Cada área já tem a sua nota TRI (a que aparece no boletim do ENEM).
A nota final do curso é a MÉDIA PONDERADA dessas notas:

    nota final = (L*pL + H*pH + N*pN + M*pM + R*pR) / (pL + pH + pN + pM + pR)

onde L, H, N, M, R são as notas e pL, pH... são os pesos do curso.
"""

# Chave usada no formulário -> nome exibido
AREAS = {
    "linguagens": "Linguagens e Códigos",
    "humanas": "Ciências Humanas",
    "natureza": "Ciências da Natureza",
    "matematica": "Matemática",
    "redacao": "Redação",
}


def media_simples(notas):
    return sum(notas.values()) / len(notas)


def media_ponderada(notas, pesos):
    soma_pesos = sum(pesos.values())
    soma = sum(notas[area] * pesos[area] for area in notas)
    return soma / soma_pesos


def calcular(notas, pesos):
    """
    notas: {"linguagens": 650.3, "humanas": 700.1, ..., "redacao": 880}
    pesos: {"linguagens": 2, ..., "redacao": 2}
    """
    soma_pesos = sum(pesos.values())

    linhas = []
    for chave, nome in AREAS.items():
        linhas.append({
            "nome": nome,
            "nota": notas[chave],
            "peso": pesos[chave],
            # quanto essa área representa da nota final, em %
            "participacao": pesos[chave] / soma_pesos * 100,
        })

    return {
        "linhas": linhas,
        "media_simples": round(media_simples(notas), 2),
        "nota_final": round(media_ponderada(notas, pesos), 2),
        "soma_pesos": soma_pesos,
    }
