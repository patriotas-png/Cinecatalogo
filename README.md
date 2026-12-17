Locadora - Catálogo de Filmes
Atividade 20 - Consultas ORM, Filtros e Paginação no Django Disciplina: Programação para Internet (IFRN - Campus Pau dos Ferros)

Integrantes
Manoel (GitHub: patriotas-png)
Alan (GitHub: Alanwayzzzi)
Tema
Catálogo de Filmes, com Título, Categoria, Diretor e Ano.

Livro tem título, ano, uma chave estrangeira para Diretor e outra para categoria.
Dados cadastrados: 10 filmes, 6 diretores  e 5 categorias.

Filtros implementados
Pesquisa por título (icontains)
Filtro por diretor
Filtro por categoria
Os filtros usam GET, podem ser combinados e são mantidos na paginação (5 filmes por página).

Captura de tela
![Listagem](screenshots/listagem.png)

Como executar
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py popular_filmes
python manage.py runserver
```