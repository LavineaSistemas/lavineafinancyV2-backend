from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CartaoViewSet

router = DefaultRouter()
router.register(r'', CartaoViewSet, basename='cartao')

urlpatterns = [path('', include(router.urls))]