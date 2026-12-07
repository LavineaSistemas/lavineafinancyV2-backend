from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Banco(models.Model):
    descritivo = models.CharField(max_length=100)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.BooleanField(default=True)

    criado_por = models.ForeignKey(User, related_name='bancos_criados', on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)
    alterado_por = models.ForeignKey(User, related_name='bancos_alterados', on_delete=models.SET_NULL, null=True, blank=True)
    alterado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.descritivo
