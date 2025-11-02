from django.shortcuts import render
from django.http import JsonResponse
from movimentacoes.models import Movimentacao

def movimentacoes_view(request):
    movimentacoes = Movimentacao.objects.all()
    data = [ {'id': mov.id, 'produto': str(mov.produto), 'usuario': str(mov.usuario), 'valor': mov.valor, 'tipo-movimentacao': mov.tipo_movimentacao, 'data-hora': str(mov.data_hora)} for mov in movimentacoes]
    return JsonResponse(data, safe=False)