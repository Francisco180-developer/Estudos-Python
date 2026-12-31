from flask import Flask, render_template, request

from calculo import AREAS, calcular
from universidades import UNIVERSIDADES

app = Flask(__name__)

OUTRA = "outra"   # faculdade fora da lista: o usuário digita os pesos


def ler_numero(texto, minimo, maximo):
    """Converte o texto do formulário em número. Devolve None se for inválido."""
    if texto is None or texto.strip() == "":
        return None
    try:
        valor = float(texto.replace(",", "."))
    except ValueError:
        return None
    if not (minimo <= valor <= maximo):
        return None
    return valor


def ler_pesos_personalizados(form, erros):
    pesos = {}
    for chave, nome in AREAS.items():
        texto = form.get(f"peso_{chave}", "")
        if texto.strip() == "":
            pesos[chave] = 1      # em branco = peso 1
            continue
        peso = ler_numero(texto, 0, 10)
        if peso is None:
            erros.append(f"Peso de {nome}: informe um número entre 0 e 10.")
        else:
            pesos[chave] = peso
    if len(pesos) == len(AREAS) and sum(pesos.values()) == 0:
        erros.append("Pesos: pelo menos um peso precisa ser maior que zero.")
    return pesos


@app.route("/", methods=["GET", "POST"])
def index():
    valores = {}      # o que o usuário digitou, para preencher o formulário de novo
    erros = []
    resultado = None
    titulo = None     # ex.: "Medicina · UFPE"

    if request.method == "POST":
        valores = request.form.to_dict()

        # 1) Nota TRI de cada área (0 a 1000)
        notas = {}
        for chave, nome in AREAS.items():
            nota = ler_numero(request.form.get(chave), 0, 1000)
            if nota is None:
                erros.append(f"{nome}: informe uma nota entre 0 e 1000.")
            else:
                notas[chave] = nota

        # 2) Pesos: da faculdade + curso, personalizados ou todos 1
        faculdade = request.form.get("faculdade", "")
        curso = request.form.get("curso", "")

        if faculdade in UNIVERSIDADES:
            uni = UNIVERSIDADES[faculdade]
            if curso in uni["cursos"]:
                pesos = uni["cursos"][curso]["pesos"]
                titulo = f'{uni["cursos"][curso]["nome"]} · {uni["nome"]}'
            else:
                erros.append(f'Curso: escolha um dos cursos da {uni["nome"]}.')
        elif faculdade == OUTRA:
            pesos = ler_pesos_personalizados(request.form, erros)
            titulo = "Pesos personalizados"
        else:
            pesos = {chave: 1 for chave in AREAS}

        if not erros:
            resultado = calcular(notas, pesos)

    return render_template(
        "index.html",
        areas=AREAS,
        universidades=UNIVERSIDADES,
        outra=OUTRA,
        valores=valores,
        erros=erros,
        resultado=resultado,
        titulo=titulo,
    )


if __name__ == "__main__":
    app.run(debug=True)
