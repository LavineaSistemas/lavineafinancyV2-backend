from rest_framework import serializers
from .models import Banco

class BancoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banco
        fields = ['id', 'descritivo', 'saldo', 'status', 'criado_em', 'alterado_em']
        read_only_fields = ['id', 'criado_em', 'alterado_em']