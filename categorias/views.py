from django.db.models import Count
from django.db.models.deletion import ProtectedError
from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import Categoria
from .serializers import CategoriaSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    serializer_class = CategoriaSerializer

    def get_queryset(self):
        return (
            Categoria.objects.filter(criado_por=self.request.user)
            .annotate(total_transacoes=Count('transacoes'))
            .order_by('descritivo')
        )

    def perform_create(self, serializer):
        serializer.save(criado_por=self.request.user, alterado_por=self.request.user)

    def perform_update(self, serializer):
        serializer.save(alterado_por=self.request.user)

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        try:
            categoria.delete()
        except ProtectedError:
            return Response(
                {'detail': 'Esta categoria possui transações vinculadas e não pode ser excluída. '
                           'Reclassifique as transações antes de excluir.'},
                status=status.HTTP_409_CONFLICT,
            )
        return Response(status=status.HTTP_204_NO_CONTENT)