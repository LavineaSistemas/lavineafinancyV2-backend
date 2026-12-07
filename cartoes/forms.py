from django import forms
from .models import Cartao

class CartaoForm(forms.ModelForm):
    class Meta:
        model = Cartao
        fields = [
            'descritivo',
            'dia_vencimento',
            'dia_melhor_compra',
            'valor_credito',
            'valor_credito_atual'
        ]