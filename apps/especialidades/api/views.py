from rest_framework import permissions, viewsets
from apps.especialidades.models import Especialidade
from .serializers import EspecialidadeSerializer

class EspecialidadeViewSet(viewsets.ModelViewSet):
    queryset = Especialidade.objects.all()
    serializer_class = EspecialidadeSerializer
    permission_classes = [permissions.IsAuthenticated]
