from django.contrib import admin
from .models import Categoria, Diretor, Filme

admin.site.register(Diretor)
admin.site.register(Categoria)


@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'ano', 'diretor', 'categoria')
    search_fields = ('titulo',)
    list_filter = ('diretor', 'categoria')
    