
from django.contrib import admin
from django.urls import path
# from django.http import JsonResponse
from movimentacoes.views import movimentacoes_create_list_view, movimentacoes_detail_view
from movimentacoes.views import saldo_create_list_view, saldo_detail_view, saldo_usuario_view


urlpatterns = [
    path('admin/', admin.site.urls),
    path('movimentacoes/', movimentacoes_create_list_view, name='movimentacoes-create-list'),
    path('movimentacoes/<int:pk>/', movimentacoes_detail_view , name='movimentacoes-deatail-view'),
    path('saldos/', saldo_create_list_view, name='saldos-create-list'),
    path('saldos/<int:pk>/', saldo_detail_view , name='saldos-deatail-view'),
    path('saldos/<str:username>/', saldo_usuario_view, name='saldo-usuario-view'), 
]
