from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TakhtiViewSet, KaajViewSet

# Rasta banao! 🛣️
router = DefaultRouter()
router.register(r'boards', TakhtiViewSet, basename='board_pather')
router.register(r'tasks', KaajViewSet, basename='kaaj_pather')

urlpatterns = [
    path('', include(router.urls)),
]
