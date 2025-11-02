
from django.contrib import admin
from django.urls import path
# from django.http import JsonResponse
from movimentacoes.views import movimentacoes_view

# def hello_view(request):
#     # return JsonResponse({'message': 'Hello World'})
#     return JsonResponse({'id': 1, 'name': 'Titanic', 'year': '1999'})

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('hello/', hello_view),
    path('movimentacoes/', movimentacoes_view, name='movimentacoes-list'),
]
