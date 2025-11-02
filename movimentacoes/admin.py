from django.contrib import admin
from movimentacoes.models import Movimentacao, SaldoUsuario

class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('produto', 'usuario', 'valor', 'tipo_movimentacao', 'data_hora' )

class SaldoUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'saldo','data_hora' )

admin.site.register(Movimentacao, MovimentacaoAdmin)
admin.site.register(SaldoUsuario, SaldoUsuarioAdmin)