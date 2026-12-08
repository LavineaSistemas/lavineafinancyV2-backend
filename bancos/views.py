from django.db.models import ProtectedError
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Banco
from .serializers import BancoSerializer

class BancoViewSet(viewsets.ModelViewSet):
    serializer_class = BancoSerializer

    def get_queryset(self):
        return Banco.objects.filter(criado_por=self.request.user).order_by('descritivo')

    def perform_create(self, serializer):
        serializer.save(criado_por=self.request.user, alterado_por=self.request.user)

    def perform_update(self, serializer):
        serializer.save(alterado_por=self.request.user)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {'detail': 'Não é possível excluir: há transações vinculadas a este banco. Inative-o em vez de excluir.'},
                status=status.HTTP_400_BAD_REQUEST,
            )