Locadora - Catálogo de Filmes
Atividade 20 - Consultas ORM, Filtros e Paginação no Django Disciplina: Programação para Internet (IFRN - Campus Pau dos Ferros)

Integrantes
Manoel (GitHub: patriotas-png)
Alan (GitHub: Alanwayzzzi)
Tema
Catálogo de Filmes, com Título, Categoria, Diretor e Ano.

O filme 

tem título, ano, uma chave estrangeira para Diretor e outra para categoria.
Dados cadastrados: 10 filmes, 6 diretores  e 5 categorias.

Filtros implementados
Pesquisa por título (icontains)
Filtro por diretor
Filtro por categoria
Os filtros usam GET, podem ser combinados e são mantidos na paginação (5 filmes por página).

Captura de tela
<img width="856" height="415" alt="Captura de tela 2026-12-17 175229" src="https://github.com/user-attachments/assets/ccea327c-d863-4126-8c66-ace8275e1a0c" />


Como executar
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py popular_filmes
python manage.py runserver
```
