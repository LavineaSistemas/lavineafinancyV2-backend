from django.db import models
from django.contrib.auth.models import User

class Cartao(models.Model):
    descritivo = models.CharField(max_length=100)
    dia_vencimento = models.IntegerField()
    dia_melhor_compra = models.IntegerField()
    valor_credito = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    valor_credito_atual = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    criado_por = models.ForeignKey(User, related_name='cartoes_criados', on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)
    alterado_por = models.ForeignKey(User, related_name='cartoes_alterados', on_delete=models.SET_NULL, null=True,
                                     blank=True)
    alterado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.descritivo} (Vencimento: dia {self.dia_vencimento})"
