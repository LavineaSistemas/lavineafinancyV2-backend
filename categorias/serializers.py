from rest_framework import serializers
from .models import Categoria

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'descritivo', 'criado_em', 'alterado_em']
        read_only_fields = ['id', 'criado_em', 'alterado_em']