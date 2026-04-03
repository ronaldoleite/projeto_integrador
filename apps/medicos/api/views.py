from datetime import date
from django.utils import timezone
from rest_framework import permissions, response, viewsets
from rest_framework.decorators import action

from apps.agendamentos.models import Agendamento
from apps.medicos.models import Medico
from apps.medicos.services import gerar_slots
from .serializers import MedicoSerializer


class MedicoViewSet(viewsets.ModelViewSet):
    queryset = Medico.objects.select_related('especialidade').all()
    serializer_class = MedicoSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['get'], url_path='horarios')
    def horarios(self, request, pk=None):
        medico = self.get_object()
        data_str = request.query_params.get('data')
        if not data_str:
            return response.Response({'detail': 'Informe a data no formato YYYY-MM-DD.'}, status=400)

        try:
            data_consulta = date.fromisoformat(data_str)
        except ValueError:
            return response.Response({'detail': 'Data inválida. Use YYYY-MM-DD.'}, status=400)

        agendas = medico.agendas.filter(dia_semana=data_consulta.weekday(), ativo=True)
        if not agendas.exists():
            return response.Response({
                'medico': medico.nome,
                'data': data_consulta,
                'horarios_disponiveis': [],
                'detail': 'Este médico não possui agenda ativa para o dia selecionado.'
            })

        agora = timezone.localtime()
        ocupados = set(
            Agendamento.objects.filter(
                medico=medico,
                data_consulta=data_consulta,
                status__in=['agendado', 'confirmado']
            ).values_list('horario_consulta', flat=True)
        )

        horarios = []
        for agenda in agendas:
            for slot in gerar_slots(agenda.hora_inicio, agenda.hora_fim, agenda.intervalo_minutos):
                if data_consulta == agora.date() and slot <= agora.time().replace(second=0, microsecond=0):
                    continue
                if slot not in ocupados:
                    horarios.append(slot.strftime('%H:%M'))

        return response.Response({
            'medico': medico.nome,
            'data': data_consulta,
            'horarios_disponiveis': sorted(set(horarios))
        })
