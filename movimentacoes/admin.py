from django.contrib import admin
from movimentacoes.models import Movimentacao

class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('produto', 'usuario', 'valor', 'tipo_movimentacao', 'data_hora' )

admin.site.register(Movimentacao, MovimentacaoAdmin)