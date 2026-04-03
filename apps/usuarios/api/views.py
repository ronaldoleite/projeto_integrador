from rest_framework import permissions, viewsets
from apps.usuarios.models import Usuario
from apps.pacientes.models import Paciente
from .serializers import PacienteSerializer, UsuarioSerializer

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all().order_by('first_name', 'last_name')
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

class MeuPerfilApiViewSet(viewsets.ModelViewSet):
    serializer_class = PacienteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Paciente.objects.filter(usuario=self.request.user)
