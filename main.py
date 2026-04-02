def filtrar_livros(livros, genero=None, ano=None):
    resultado = []

    for livro in livros:
        if genero is not None and livro["genero"] != genero:
            continue
        if ano is not None and livro["ano"] != ano:
            continue
        resultado.append(livro)

    return resultado