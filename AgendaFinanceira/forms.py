from django import forms

from categorias.models import Categoria
from .models import Transacao

class TransacaoForm(forms.ModelForm):
    repetir_por_meses = forms.IntegerField(
        label="Repetir por quantos meses?",
        min_value=0,
        initial=0,
        required=False
    )

    entrada = forms.DecimalField(localize=True, required=False)
    saida = forms.DecimalField(localize=True, required=False)

    class Meta:
        model = Transacao
        fields = ['data', 'descritivo','categoria', 'entrada', 'saida', 'efetivado', 'banco', 'repetir_por_meses']
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        # Se o usuário for passado na inicialização do form na View,
        # filtra apenas as categorias criadas por ele
        if user:
            self.fields['categoria'].queryset = Categoria.objects.filter(criado_por=user).order_by('descritivo')
            self.fields['banco'].queryset = self.fields['banco'].queryset.filter(criado_por=user).order_by('descritivo')