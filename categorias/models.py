from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    descritivo = models.CharField(max_length=100)

    criado_por = models.ForeignKey(
        User,
        related_name='categorias_criadas',
        on_delete=models.CASCADE
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    alterado_por = models.ForeignKey(
        User,
        related_name='categorias_alteradas',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    alterado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.descritivo