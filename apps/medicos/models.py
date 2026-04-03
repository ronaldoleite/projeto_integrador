from django.db import models
from apps.especialidades.models import Especialidade

class Medico(models.Model):
    nome = models.CharField(max_length=150)
    crm = models.CharField(max_length=30, unique=True)
    telefone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    especialidade = models.ForeignKey(Especialidade, on_delete=models.PROTECT, related_name='medicos')
    ativo = models.BooleanField(default=True)
    observacoes = models.TextField(blank=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} - {self.especialidade.nome}'

class AgendaMedico(models.Model):
    DIAS_SEMANA = (
        (0, 'Segunda-feira'),
        (1, 'Terça-feira'),
        (2, 'Quarta-feira'),
        (3, 'Quinta-feira'),
        (4, 'Sexta-feira'),
        (5, 'Sábado'),
        (6, 'Domingo'),
    )

    medico = models.ForeignKey(Medico, on_delete=models.CASCADE, related_name='agendas')
    dia_semana = models.IntegerField(choices=DIAS_SEMANA)
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()
    intervalo_minutos = models.PositiveIntegerField(default=30)
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Agenda do médico'
        verbose_name_plural = 'Agendas dos médicos'
        ordering = ['medico', 'dia_semana', 'hora_inicio']

    def __str__(self):
        return f'{self.medico.nome} - {self.get_dia_semana_display()}'
