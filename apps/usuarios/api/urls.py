from rest_framework.routers import DefaultRouter
from .views import MeuPerfilApiViewSet, UsuarioViewSet

router = DefaultRouter()
router.register('usuarios', UsuarioViewSet, basename='usuarios')
router.register('meu-perfil', MeuPerfilApiViewSet, basename='meu-perfil')

urlpatterns = router.urls
