from rest_framework import permissions, response, status, viewsets
from rest_framework.decorators import action
from apps.agendamentos.models import Agendamento
from apps.pacientes.models import Paciente
from .serializers import AgendamentoSerializer

class AgendamentoViewSet(viewsets.ModelViewSet):
    queryset = Agendamento.objects.select_related('paciente__usuario', 'medico__especialidade', 'especialidade').all()
    serializer_class = AgendamentoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = super().get_queryset()
        if getattr(user, 'tipo_usuario', None) == 'paciente':
            return qs.filter(paciente__usuario=user)
        return qs

    def perform_create(self, serializer):
        user = self.request.user
        if user.tipo_usuario == 'paciente':
            paciente, _ = Paciente.objects.get_or_create(usuario=user)
            serializer.save(paciente=paciente)
        else:
            serializer.save()

    @action(detail=True, methods=['patch'], url_path='cancelar')
    def cancelar(self, request, pk=None):
        agendamento = self.get_object()
        agendamento.status = 'cancelado'
        agendamento.save(update_fields=['status', 'atualizado_em'])
        return response.Response({'detail': 'Agendamento cancelado com sucesso.'}, status=status.HTTP_200_OK)
