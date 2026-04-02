from app import app

def test_buscar_todos_livros():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Dom Casmurro" in response.data


def test_filtrar_por_genero():
    client = app.test_client()

    response = client.get("/?genero=Fantasia")

    assert response.status_code == 200
    assert b"O Hobbit" in response.data


def test_sem_resultados():
    client = app.test_client()

    response = client.get("/?genero=AAAA")

    assert response.status_code == 200
    assert b"Nenhum livro encontrado" in response.data