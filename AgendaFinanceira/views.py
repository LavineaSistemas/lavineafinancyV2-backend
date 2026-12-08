import calendar
from datetime import date
from dateutil.relativedelta import relativedelta
from django.db.models import Sum, F
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from bancos.models import Banco
from .models import Transacao
from .serializers import TransacaoSerializer


class TransacaoViewSet(viewsets.ModelViewSet):
    serializer_class = TransacaoSerializer

    def get_queryset(self):
        return (
            Transacao.objects.filter(criado_por=self.request.user)
            .select_related('categoria', 'banco')
            .order_by('-data')
        )

    def perform_create(self, serializer):
        repetir = serializer.validated_data.pop('repetir_por_meses', 0)
        transacao = serializer.save(
            criado_por=self.request.user,
            alterado_por=self.request.user
        )

        # Gera as parcelas mensais futuras mantendo categoria e banco
        for i in range(1, repetir + 1):
            nova_data = transacao.data + relativedelta(months=i)
            Transacao.objects.create(
                data=nova_data,
                descritivo=f"{transacao.descritivo} (parcela {i})",
                categoria=transacao.categoria,
                entrada=transacao.entrada,
                saida=transacao.saida,
                banco=transacao.banco,
                criado_por=self.request.user,
                alterado_por=self.request.user
            )

    def perform_update(self, serializer):
        serializer.validated_data.pop('repetir_por_meses', None)
        serializer.save(alterado_por=self.request.user)

    @action(detail=True, methods=['post'])
    def efetivar(self, request, pk=None):
        transacao = self.get_object()

        if transacao.efetivado:
            return Response(
                {'detail': 'Esta transação já havia sido efetivada anteriormente.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if transacao.banco_id:
            Banco.objects.filter(id=transacao.banco_id).update(
                saldo=F('saldo') + transacao.entrada - transacao.saida
            )

        transacao.efetivado = True
        transacao.alterado_por = request.user
        transacao.save(update_fields=['efetivado', 'alterado_por', 'alterado_em'])

        return Response({'detail': 'Transação efetivada e saldo atualizado!', 'efetivado': True})


@api_view(['GET'])
def dashboard_api(request):
    hoje = date.today()
    mes = int(request.query_params.get('mes', hoje.month))
    ano = int(request.query_params.get('ano', hoje.year))

    # Mês de referência: alimenta os cards e o gráfico por categoria
    inicio_mes = date(ano, mes, 1)
    _, ultimo_dia = calendar.monthrange(ano, mes)
    fim_mes = date(ano, mes, ultimo_dia)

    # Janela da tabela de lançamentos: mês anterior, mês de referência e os 2 seguintes
    inicio_janela = inicio_mes - relativedelta(months=1)
    fim_janela = inicio_mes + relativedelta(months=3, days=-1)
    meses = [(inicio_mes + relativedelta(months=i)).strftime('%Y-%m') for i in range(-1, 3)]

    saldos_agregados = Banco.objects.filter(criado_por=request.user).aggregate(saldo_total=Sum('saldo'))
    saldo_geral = float(saldos_agregados.get('saldo_total') or 0)

    transacoes = (
        Transacao.objects.filter(criado_por=request.user, data__range=(inicio_janela, fim_janela))
        .select_related('categoria', 'banco')
        .order_by('data')
    )

    # O saldo projetado acompanha toda a janela: parte do saldo atual dos bancos
    # e soma apenas o que ainda não foi efetivado
    saldo_auxiliar = saldo_geral
    transacoes_serializadas = []
    for t in transacoes:
        if not t.efetivado:
            saldo_auxiliar = (saldo_auxiliar + float(t.entrada)) - float(t.saida)
        item = TransacaoSerializer(t).data
        item['saldo_projetado'] = round(saldo_auxiliar, 2)
        transacoes_serializadas.append(item)

    agregado_mes = Transacao.objects.filter(
        criado_por=request.user, data__range=(inicio_mes, fim_mes)
    ).aggregate(total_entradas=Sum('entrada'), total_saidas=Sum('saida'))

    agrupado_categorias = (
        Transacao.objects.filter(
            criado_por=request.user, categoria__isnull=False, data__range=(inicio_mes, fim_mes)
        )
        .values('categoria__descritivo')
        .annotate(total_entrada=Sum('entrada'), total_saida=Sum('saida'))
        .order_by('categoria__descritivo')
    )

    return Response({
        'periodo': f"{mes:02d}/{ano}",
        'mes_referencia': f"{ano}-{mes:02d}",
        'meses': meses,
        'saldo_geral': saldo_geral,
        'soma_entradas_mes': float(agregado_mes.get('total_entradas') or 0),
        'soma_saidas_mes': float(agregado_mes.get('total_saidas') or 0),
        'grafico_categorias': [
            {
                'categoria': item['categoria__descritivo'],
                'entradas': float(item['total_entrada'] or 0),
                'saidas': float(item['total_saida'] or 0),
            }
            for item in agrupado_categorias
        ],
        'transacoes': transacoes_serializadas,
    })