from rest_framework import serializers
from .models import Cartao

class CartaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cartao
        fields = [
            'id', 'descritivo', 'dia_vencimento', 'dia_melhor_compra',
            'valor_credito', 'valor_credito_atual', 'criado_em', 'alterado_em'
        ]
        read_only_fields = ['id', 'criado_em', 'alterado_em']