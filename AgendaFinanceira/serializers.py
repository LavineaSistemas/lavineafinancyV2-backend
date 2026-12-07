from rest_framework import serializers
from .models import Transacao

class TransacaoSerializer(serializers.ModelSerializer):
    categoria_nome = serializers.CharField(source='categoria.descritivo', read_only=True)
    banco_nome = serializers.CharField(source='banco.descritivo', read_only=True)
    repetir_por_meses = serializers.IntegerField(write_only=True, required=False, default=0, min_value=0)

    class Meta:
        model = Transacao
        fields = [
            'id', 'data', 'descritivo', 'categoria', 'categoria_nome',
            'banco', 'banco_nome', 'entrada', 'saida', 'saldo',
            'efetivado', 'repetir_por_meses', 'criado_em', 'alterado_em'
        ]
        read_only_fields = ['id', 'saldo', 'criado_em', 'alterado_em']