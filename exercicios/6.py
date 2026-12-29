import json

filme = {
    "titulo": "Interestelar",
    "genero": "Ficção científica",
    "ano": 2014,
    "assistido": False,
    "notas": [9, 10, 8]
}

with open('filme.json', 'w', encoding='utf-8') as arquivo:
    json.dump(filme, arquivo, ensure_ascii=False, indent=5)


