"""
Pesos de cada curso no SISU 2026 (1ª edição), por universidade.

Cada universidade define os próprios pesos no documento de adesão ao SISU.
Para acrescentar uma faculdade, copie um dos blocos abaixo e troque os dados.

Ordem dos pesos em p(...): linguagens, humanas, natureza, matematica, redacao
"""


def p(linguagens, humanas, natureza, matematica, redacao):
    return {
        "linguagens": linguagens,
        "humanas": humanas,
        "natureza": natureza,
        "matematica": matematica,
        "redacao": redacao,
    }


UNIVERSIDADES = {
    "ufpe": {
        "nome": "UFPE",
        "nome_completo": "Universidade Federal de Pernambuco",
        "campus": "Recife",
        "fonte": "Resolução CEPE/UFPE nº 12/2025",
        "observacao": "",
        "cursos": {
            "administracao":       {"nome": "Administração",            "pesos": p(2,   2,   1,   2.5, 2.5)},
            "arquitetura":         {"nome": "Arquitetura e Urbanismo",  "pesos": p(1.5, 2.5, 2,   2,   2)},
            "ciencia_computacao":  {"nome": "Ciência da Computação",    "pesos": p(2,   1,   1,   4,   2)},
            "ciencias_biologicas": {"nome": "Ciências Biológicas",      "pesos": p(1,   1,   3.5, 2,   2.5)},
            "ciencias_contabeis":  {"nome": "Ciências Contábeis",       "pesos": p(1.5, 1.5, 1,   3,   3)},
            "economia":            {"nome": "Ciências Econômicas",      "pesos": p(2,   2,   1,   4,   1)},
            "direito":             {"nome": "Direito",                  "pesos": p(3,   2,   1,   1,   3)},
            "enfermagem":          {"nome": "Enfermagem",               "pesos": p(2,   1,   2.5, 1.5, 3)},
            "eng_civil":           {"nome": "Engenharia Civil",         "pesos": p(2,   1,   2,   3.5, 1.5)},
            "eng_computacao":      {"nome": "Engenharia da Computação", "pesos": p(1,   1,   2,   4,   2)},
            "eng_producao":        {"nome": "Engenharia de Produção",   "pesos": p(1,   1,   2,   4,   2)},
            "eng_eletrica":        {"nome": "Engenharia Elétrica",      "pesos": p(1,   1,   2,   3.5, 2.5)},
            "farmacia":            {"nome": "Farmácia",                 "pesos": p(1.5, 1,   3,   2,   2.5)},
            "fisioterapia":        {"nome": "Fisioterapia",             "pesos": p(2,   1,   3,   1,   3)},
            "historia":            {"nome": "História",                 "pesos": p(2,   3,   1,   1,   3)},
            "jornalismo":          {"nome": "Jornalismo",               "pesos": p(2.5, 2.5, 1,   1,   3)},
            "letras":              {"nome": "Letras",                   "pesos": p(3,   2.5, 1,   1,   2.5)},
            "medicina":            {"nome": "Medicina",                 "pesos": p(2,   1,   3,   2,   2)},
            "nutricao":            {"nome": "Nutrição",                 "pesos": p(1.5, 1.5, 2.5, 2,   2.5)},
            "odontologia":         {"nome": "Odontologia",              "pesos": p(1.5, 1.5, 3,   1,   3)},
            "pedagogia":           {"nome": "Pedagogia",                "pesos": p(2.5, 2,   1,   1.5, 3)},
            "psicologia":          {"nome": "Psicologia",               "pesos": p(1.5, 3,   2,   1,   2.5)},
            "sistemas_informacao": {"nome": "Sistemas de Informação",   "pesos": p(1,   1,   1,   4,   3)},
        },
    },

    "ufrgs": {
        "nome": "UFRGS",
        "nome_completo": "Universidade Federal do Rio Grande do Sul",
        "campus": "Porto Alegre",
        "fonte": "Termo de Adesão da UFRGS ao SISU 2026",
        "observacao": "",
        "cursos": {
            "administracao":       {"nome": "Administração",            "pesos": p(2, 2, 1, 3, 2)},
            "arquitetura":         {"nome": "Arquitetura e Urbanismo",  "pesos": p(3, 2, 2, 2, 1)},
            "ciencia_computacao":  {"nome": "Ciência da Computação",    "pesos": p(2, 2, 2, 3, 1)},
            "ciencias_biologicas": {"nome": "Ciências Biológicas",      "pesos": p(2, 1, 3, 2, 2)},
            "ciencias_contabeis":  {"nome": "Ciências Contábeis",       "pesos": p(3, 2, 1, 3, 1)},
            "economia":            {"nome": "Ciências Econômicas",      "pesos": p(2, 2, 2, 2, 2)},
            "direito":             {"nome": "Direito (Ciências Jurídicas e Sociais)", "pesos": p(3, 3, 1, 2, 1)},
            "enfermagem":          {"nome": "Enfermagem",               "pesos": p(3, 2, 3, 1, 1)},
            "eng_civil":           {"nome": "Engenharia Civil",         "pesos": p(2, 1, 3, 3, 1)},
            "eng_computacao":      {"nome": "Engenharia de Computação", "pesos": p(2, 2, 2, 3, 1)},
            "eng_producao":        {"nome": "Engenharia de Produção",   "pesos": p(2, 1, 3, 3, 1)},
            "eng_eletrica":        {"nome": "Engenharia Elétrica",      "pesos": p(2, 1, 3, 3, 1)},
            "farmacia":            {"nome": "Farmácia",                 "pesos": p(2, 2, 3, 2, 1)},
            "fisioterapia":        {"nome": "Fisioterapia",             "pesos": p(2, 3, 3, 1, 1)},
            "historia":            {"nome": "História",                 "pesos": p(2, 3, 2, 1, 2)},
            "jornalismo":          {"nome": "Jornalismo",               "pesos": p(3, 3, 1, 1, 2)},
            "letras":              {"nome": "Letras",                   "pesos": p(3, 3, 1, 1, 2)},
            "medicina":            {"nome": "Medicina",                 "pesos": p(3, 2, 2, 1, 2)},
            "nutricao":            {"nome": "Nutrição",                 "pesos": p(2, 2, 3, 1, 2)},
            "odontologia":         {"nome": "Odontologia",              "pesos": p(2, 3, 3, 1, 1)},
            "pedagogia":           {"nome": "Pedagogia",                "pesos": p(3, 2, 2, 2, 1)},
            "psicologia":          {"nome": "Psicologia",               "pesos": p(2, 2, 2, 2, 2)},
        },
    },

    "ufmg": {
        "nome": "UFMG",
        "nome_completo": "Universidade Federal de Minas Gerais",
        "campus": "Belo Horizonte",
        "fonte": "Termo de Adesão da UFMG ao SISU 2026",
        "observacao": "Na UFMG todos os cursos usam peso 1, então a nota do curso é igual à média simples.",
        "cursos": {
            "administracao":   {"nome": "Administração",            "pesos": p(1, 1, 1, 1, 1)},
            "arquitetura":     {"nome": "Arquitetura e Urbanismo",  "pesos": p(1, 1, 1, 1, 1)},
            "ciencias_contabeis": {"nome": "Ciências Contábeis",    "pesos": p(1, 1, 1, 1, 1)},
            "economia":        {"nome": "Ciências Econômicas",      "pesos": p(1, 1, 1, 1, 1)},
            "direito":         {"nome": "Direito",                  "pesos": p(1, 1, 1, 1, 1)},
            "enfermagem":      {"nome": "Enfermagem",               "pesos": p(1, 1, 1, 1, 1)},
            "eng_civil":       {"nome": "Engenharia Civil",         "pesos": p(1, 1, 1, 1, 1)},
            "eng_computacao":  {"nome": "Engenharia de Computação", "pesos": p(1, 1, 1, 1, 1)},
            "eng_producao":    {"nome": "Engenharia de Produção",   "pesos": p(1, 1, 1, 1, 1)},
            "eng_eletrica":    {"nome": "Engenharia Elétrica",      "pesos": p(1, 1, 1, 1, 1)},
            "farmacia":        {"nome": "Farmácia",                 "pesos": p(1, 1, 1, 1, 1)},
            "fisioterapia":    {"nome": "Fisioterapia",             "pesos": p(1, 1, 1, 1, 1)},
            "jornalismo":      {"nome": "Jornalismo",               "pesos": p(1, 1, 1, 1, 1)},
            "letras":          {"nome": "Letras",                   "pesos": p(1, 1, 1, 1, 1)},
            "medicina":        {"nome": "Medicina",                 "pesos": p(1, 1, 1, 1, 1)},
            "nutricao":        {"nome": "Nutrição",                 "pesos": p(1, 1, 1, 1, 1)},
            "odontologia":     {"nome": "Odontologia",              "pesos": p(1, 1, 1, 1, 1)},
            "pedagogia":       {"nome": "Pedagogia",                "pesos": p(1, 1, 1, 1, 1)},
            "psicologia":      {"nome": "Psicologia",               "pesos": p(1, 1, 1, 1, 1)},
        },
    },

    "unb": {
        "nome": "UnB",
        "nome_completo": "Universidade de Brasília",
        "campus": "Darcy Ribeiro",
        "fonte": "Termo de Adesão da UnB ao SISU 2026",
        "observacao": "A UnB oferece poucos cursos pelo SISU; aqui estão os da lista que estão disponíveis.",
        "cursos": {
            "historia":  {"nome": "História (Licenciatura)",           "pesos": p(4, 4, 2, 2, 1)},
            "letras":    {"nome": "Letras – Português (Licenciatura)", "pesos": p(4, 4, 2, 2, 1)},
            "pedagogia": {"nome": "Pedagogia (Licenciatura)",          "pesos": p(4, 4, 2, 2, 1)},
        },
    },
}
