import json

with open('filme.json', 'r', encoding="utf-8") as arquivo:
          info = json.load(arquivo)
media = sum(info["notas"]) / len(info["notas"])

print(f'Título: {info["titulo"]}')
print(f'Gênero: {info["genero"]}')
print(f'Média das notas: {media}')

info["assistido"] = True
info["notas"].append(7)

with open('filme.json', 'w', encoding='utf-8') as arquivo:
        json.dump(info, arquivo, ensure_ascii=False, indent=5)