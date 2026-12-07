from rest_framework import viewsets
from .models import Cartao
from .serializers import CartaoSerializer

class CartaoViewSet(viewsets.ModelViewSet):
    serializer_class = CartaoSerializer

    def get_queryset(self):
        return Cartao.objects.filter(criado_por=self.request.user).order_by('descritivo')

    def perform_create(self, serializer):
        serializer.save(criado_por=self.request.user, alterado_por=self.request.user)

    def perform_update(self, serializer):
        serializer.save(alterado_por=self.request.user)