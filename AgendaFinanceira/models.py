from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date
from categorias.models import Categoria

class Transacao(models.Model):
    data = models.DateField(default=date.today)
    descritivo = models.CharField(max_length=200)

    categoria = models.ForeignKey(
        Categoria,
        related_name='transacoes',
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    entrada = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    saida = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    saldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    efetivado = models.BooleanField(default=False)
    banco = models.ForeignKey('bancos.Banco', related_name='transacoes', on_delete=models.PROTECT, null=True, blank=True)

    criado_por = models.ForeignKey(User, related_name='transacoes_criadas', on_delete=models.CASCADE, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    alterado_por = models.ForeignKey(User, related_name='transacoes_alteradas', on_delete=models.SET_NULL, null=True, blank=True)
    alterado_em = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.saldo = self.entrada - self.saida
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.descritivo} - {self.data}"
