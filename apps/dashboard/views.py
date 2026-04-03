from django.db.models import Count
from django.shortcuts import render
from django.utils import timezone

from apps.agendamentos.models import Agendamento
from apps.core.permissions import admin_required
from apps.especialidades.models import Especialidade
from apps.medicos.models import Medico
from apps.pacientes.models import Paciente
from apps.usuarios.models import Usuario


@admin_required
def home(request):
    hoje = timezone.localdate()
    contexto = {
        'total_medicos': Medico.objects.count(),
        'total_especialidades': Especialidade.objects.count(),
        'total_pacientes': Paciente.objects.count(),
        'total_usuarios': Usuario.objects.count(),
        'total_agendamentos_ativos': Agendamento.objects.filter(status__in=['agendado', 'confirmado']).count(),
        'total_agendamentos_hoje': Agendamento.objects.filter(data_consulta=hoje).count(),
        'total_confirmados_hoje': Agendamento.objects.filter(data_consulta=hoje, status='confirmado').count(),
        'agendamentos_recentes': Agendamento.objects.select_related(
            'paciente__usuario', 'medico__especialidade', 'especialidade'
        )[:10],
        'especialidades_populares': Especialidade.objects.annotate(total=Count('agendamentos')).order_by('-total', 'nome')[:5],
    }
    return render(request, 'painel/dashboard.html', contexto)
