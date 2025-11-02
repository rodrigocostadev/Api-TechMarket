from django.db import models

class Movimentacao(models.Model):
    produto = models.CharField(max_length=100)
    usuario = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    tipo_movimentacao = models.CharField(max_length=100 )
    data_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (f" Movimentacao: {self.tipo_movimentacao} / Valor: {self.valor} / Dia {self.data_hora}")


class SaldoUsuario(models.Model):
    usuario = models.CharField(max_length=100)
    saldo = models.DecimalField(max_digits=10, decimal_places=2)
    data_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (f" Usuario: {self.usuario} / Saldo: {self.saldo}" )
