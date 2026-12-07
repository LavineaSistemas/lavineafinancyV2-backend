from .models import Banco
from django import forms

class BancoForm(forms.ModelForm):
    class Meta:
        model = Banco
        fields = ['descritivo', 'saldo', 'status']
