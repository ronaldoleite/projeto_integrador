from django.contrib import admin
from .models import Agendamento

@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'medico', 'especialidade', 'data_consulta', 'horario_consulta', 'status')
    list_filter = ('status', 'especialidade', 'data_consulta')
    search_fields = ('paciente__usuario__first_name', 'paciente__usuario__last_name', 'medico__nome')
