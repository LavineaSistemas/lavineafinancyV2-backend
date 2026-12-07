from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransacaoViewSet, dashboard_api

router = DefaultRouter()
router.register(r'transacoes', TransacaoViewSet, basename='transacao')

urlpatterns = [
    path('dashboard/', dashboard_api, name='dashboard_api'),
    path('', include(router.urls)),
]