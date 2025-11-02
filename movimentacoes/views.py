from django.shortcuts import render
from django.http import JsonResponse
from movimentacoes.models import Movimentacao, SaldoUsuario
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth.models import User

@csrf_exempt
def movimentacoes_create_list_view(request):
    if request.method == 'GET':
        movimentacoes = Movimentacao.objects.all()
        data = [ {'id': mov.id, 'produto': str(mov.produto), 'usuario': str(mov.usuario), 'valor': mov.valor, 'tipo-movimentacao': mov.tipo_movimentacao, 'data-hora': str(mov.data_hora)} for mov in movimentacoes]
        return JsonResponse(data, safe=False)
    
    if request.method == 'POST':
        data = json.loads(request.body.decode('utf-8'))
        new_mov = Movimentacao(produto=data['produto'],usuario=data['usuario'],valor=data['valor'],tipo_movimentacao=data['tipo-movimentacao'])
        new_mov.save()
        return JsonResponse(
            {'id': new_mov.id, 'produto': str(new_mov.produto), 'usuario': str(new_mov.usuario), 'valor': new_mov.valor, 'tipo-movimentacao': new_mov.tipo_movimentacao, 'data-hora': str(new_mov.data_hora)},
            status=201,
        )

def movimentacoes_detail_view(request, pk):
    mov = Movimentacao.objects.get(pk=pk)
    data = {'id': mov.id, 'produto': str(mov.produto), 'usuario': str(mov.usuario), 'valor': mov.valor, 'tipo-movimentacao': mov.tipo_movimentacao, 'data-hora': str(mov.data_hora)}
    return JsonResponse(data, safe=False)
    


@csrf_exempt
def saldo_create_list_view(request):
    if request.method == 'GET':
        usuario = request.GET.get('usuario')
        if usuario:
            saldos = SaldoUsuario.objects.filter(usuario__username=usuario)
        else:
            saldos = SaldoUsuario.objects.all()
        
        data = [
            {
                'id': saldo.id,
                'usuario': str(saldo.usuario),
                'saldo': saldo.saldo,
                'data-hora': str(saldo.data_hora)
            }
            for saldo in saldos
        ]
        return JsonResponse(data, safe=False)
    
    if request.method == 'POST':
        data = json.loads(request.body.decode('utf-8'))
        new_saldo = SaldoUsuario(usuario=data['usuario'],saldo=data['saldo'])
        new_saldo.save()
        return JsonResponse(
            {'id': new_saldo.id, 'usuario': str(new_saldo.usuario), 'saldo': new_saldo.saldo, 'data-hora': str(new_saldo.data_hora)},
            status=201,
        )
    
def saldo_detail_view(request, pk):
    saldo = SaldoUsuario.objects.get(pk=pk)
    data = {'id': saldo.id, 'usuario': str(saldo.usuario), 'saldo': saldo.valor, 'data-hora': str(saldo.data_hora)}
    return JsonResponse(data, safe=False)


@csrf_exempt
def saldo_usuario_view(request, username):
    """
    Endpoint: GET /saldos/<username>/
    Retorna o saldo de um usuário específico.
    """
    if request.method == 'GET':
        try:

            saldo = SaldoUsuario.objects.filter(usuario=username).order_by('-data_hora').first()

            data = {
                'id': saldo.id,
                'usuario': str(saldo.usuario),
                'saldo': saldo.saldo,
                'data-hora': str(saldo.data_hora)
            }
            return JsonResponse(data, safe=False, status=200)
        except User.DoesNotExist:
            return JsonResponse({'error': 'Usuário não encontrado.'}, status=404)
        except SaldoUsuario.DoesNotExist:
            return JsonResponse({'error': 'Saldo não encontrado para este usuário.'}, status=404)
    else:
        return JsonResponse({'error': 'Método não permitido.'}, status=405)


    


# @csrf_exempt
# def saldo_create_list_view(request):
#     if request.method == 'GET':
#         saldos = SaldoUsuario.objects.all()
#         data = [ {'id': saldo.id, 'usuario': str(saldo.usuario), 'saldo': saldo.saldo, 'data-hora': str(saldo.data_hora)} for saldo in saldos]
#         return JsonResponse(data, safe=False)