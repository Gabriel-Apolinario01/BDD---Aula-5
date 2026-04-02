Projeto: Livraria - MVP com BDD

Descrição:
Este projeto implementa um MVP (Minimum Product Viable) de uma aplicação de livraria.
O sistema permite ao usuário visualizar uma lista de livros e aplicar filtros por gênero e ano.

O desenvolvimento foi realizado utilizando BDD (Behavior-Driven Development) e abordagem top-down.

Funcionalidades:
- Visualizar lista de livros
- Filtrar livros por gênero
- Filtrar livros por ano
- Exibir mensagem quando não há resultados

BDD - Cenários:

Cenário 1:
Dado que o usuário está na página inicial
Quando ele não aplica filtros
Então o sistema deve exibir todos os livros

Cenário 2:
Dado que o usuário está na página inicial
Quando ele filtra por gênero "Fantasia"
Então o sistema deve exibir apenas livros desse gênero

Cenário 3:
Dado que o usuário está na página inicial
Quando ele realiza uma busca sem resultados
Então o sistema deve exibir a mensagem "Nenhum livro encontrado"

Testes:
Os testes foram implementados utilizando pytest, validando os comportamentos descritos nos cenários BDD.

Como executar:
1. Acessar a pasta do projeto
2. Executar o comando: python app.py
3. Abrir no navegador: http://127.0.0.1:5000

Tecnologias utilizadas:
- Python
- Flask
- HTML
- CSS
- Pytest

Objetivo do MVP:
Validar a funcionalidade principal de busca de livros com o menor esforço possível.