from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Categoria, Diretor, Filme


def lista_filmes(request):
    # 1. Lê os parâmetros da URL
    busca = request.GET.get('q', '').strip()
    diretor_id = request.GET.get('diretor', '')
    categoria_id = request.GET.get('categoria', '')

    # 2. Consulta base, já trazendo os relacionamentos
    filmes = Filme.objects.select_related('diretor', 'categoria')

    # 3. Aplica os filtros, um sobre o outro
    if busca:
        filmes = filmes.filter(titulo__icontains=busca)
    if diretor_id.isdecimal():
        filmes = filmes.filter(diretor_id=diretor_id)
    if categoria_id.isdecimal():
        filmes = filmes.filter(categoria_id=categoria_id)

    # 4. Pagina DEPOIS de filtrar: 5 por página
    paginator = Paginator(filmes, 5)
    page_obj = paginator.get_page(request.GET.get('page'))

    # 5. Guarda os filtros para usar nos links de paginação
    parametros = request.GET.copy()
    parametros.pop('page', None)

    contexto = {
        'page_obj': page_obj,
        'diretores': Diretor.objects.all(),
        'categorias': Categoria.objects.all(),
        'busca': busca,
        'diretor_id': diretor_id,
        'categoria_id': categoria_id,
        'parametros': parametros.urlencode(),
    }
    return render(request, 'filmes/lista.html', contexto)