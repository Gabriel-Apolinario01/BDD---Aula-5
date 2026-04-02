from flask import Flask, render_template, request
from lista_livros import livros

app = Flask(__name__)


def filtrar_livros(lista, genero=None, ano=None):
    resultado = []

    for livro in lista:
        if genero and livro["genero"].lower() != genero.lower():
            continue

        if ano:
            try:
                if livro["ano"] != int(ano):
                    continue
            except:
                continue

        resultado.append(livro)

    return resultado


@app.route("/", methods=["GET", "POST"])
def index():
    resultado = livros
    mensagem = ""

    if request.method == "POST":
        genero = request.form.get("genero")
        ano = request.form.get("ano")

        resultado = filtrar_livros(livros, genero, ano)

        if not resultado:
            mensagem = "Nenhum livro encontrado"

    return render_template("index.html", livros=resultado, mensagem=mensagem)


if __name__ == "__main__":
    app.run(debug=True)