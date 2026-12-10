from rest_framework import serializers
from .models import Categoria


class CategoriaSerializer(serializers.ModelSerializer):
    # Preenchido pela annotate() da view; em create devolve 0
    total_transacoes = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Categoria
        fields = ['id', 'descritivo', 'total_transacoes', 'criado_em', 'alterado_em']
        read_only_fields = ['id', 'criado_em', 'alterado_em']

    def validate_descritivo(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Informe o nome da categoria.')

        user = self.context['request'].user
        qs = Categoria.objects.filter(criado_por=user, descritivo__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError('Você já possui uma categoria com esse nome.')
        return value