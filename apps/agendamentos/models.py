from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone
from apps.especialidades.models import Especialidade
from apps.medicos.models import Medico
from apps.pacientes.models import Paciente


class Agendamento(models.Model):
    STATUS_CHOICES = (
        ('agendado', 'Agendado'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado'),
        ('realizado', 'Realizado'),
        ('faltou', 'Faltou'),
    )

    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='agendamentos')
    medico = models.ForeignKey(Medico, on_delete=models.PROTECT, related_name='agendamentos')
    especialidade = models.ForeignKey(Especialidade, on_delete=models.PROTECT, related_name='agendamentos')
    data_consulta = models.DateField()
    horario_consulta = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='agendado')
    observacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-data_consulta', '-horario_consulta']
        constraints = [
            models.UniqueConstraint(
                fields=['medico', 'data_consulta', 'horario_consulta'],
                condition=models.Q(status__in=['agendado', 'confirmado']),
                name='unique_agendamento_ativo_por_medico_horario'
            )
        ]

    def clean(self):
        if self.especialidade_id and self.medico_id and self.medico.especialidade_id != self.especialidade_id:
            raise ValidationError('A especialidade do agendamento deve ser a mesma do médico.')

        data_hora_consulta = timezone.make_aware(
            timezone.datetime.combine(self.data_consulta, self.horario_consulta),
            timezone.get_current_timezone()
        )
        if data_hora_consulta <= timezone.localtime():
            raise ValidationError('Não é permitido agendar ou mover consultas para um horário passado.')

        conflito = Agendamento.objects.filter(
            medico=self.medico,
            data_consulta=self.data_consulta,
            horario_consulta=self.horario_consulta,
            status__in=['agendado', 'confirmado']
        ).exclude(pk=self.pk)
        if conflito.exists():
            raise ValidationError('Já existe um agendamento ativo para este médico neste horário.')

    def __str__(self):
        return f'{self.paciente} - {self.medico} - {self.data_consulta} {self.horario_consulta}'
