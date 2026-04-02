from lista_livros import livros
from main import filtrar_livros


def test_filtrar_por_genero():
    resultado = filtrar_livros(livros, genero="Fantasia")

    assert len(resultado) > 0
    for livro in resultado:
        assert livro["genero"] == "Fantasia"


def test_filtrar_por_ano():
    resultado = filtrar_livros(livros, ano=2005)

    assert len(resultado) > 0
    for livro in resultado:
        assert livro["ano"] == 2005


def test_filtrar_por_genero_e_ano():
    resultado = filtrar_livros(livros, genero="Fantasia", ano=2005)

    for livro in resultado:
        assert livro["genero"] == "Fantasia"
        assert livro["ano"] == 2005


def test_sem_filtro_retorna_todos():
    resultado = filtrar_livros(livros)

    assert resultado == livros


def test_filtro_sem_resultado():
    resultado = filtrar_livros(livros, genero="Fantasia", ano=1800)

    assert resultado == []