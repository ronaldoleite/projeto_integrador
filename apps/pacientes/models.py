from datetime import date
from django.db import models
from django.core.validators import RegexValidator
from apps.usuarios.models import Usuario

class Paciente(models.Model):
    SEXO_CHOICES = (
        ('masculino', 'Masculino'),
        ('feminino', 'Feminino'),
        ('outro', 'Outro'),
        ('nao_informar', 'Prefiro não informar'),
    )

    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='paciente')
    data_nascimento = models.DateField(null=True, blank=True)
    sexo = models.CharField(max_length=20, choices=SEXO_CHOICES, blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    cpf = models.CharField(
        max_length=14,
        unique=True,
        null=True,
        blank=True,
        validators=[RegexValidator(regex=r'^\d{3}\.?\d{3}\.?\d{3}\-?\d{2}$', message='CPF inválido.')]
    )
    cep = models.CharField(max_length=9, blank=True)
    rua = models.CharField(max_length=150, blank=True)
    numero = models.CharField(max_length=20, blank=True)
    complemento = models.CharField(max_length=100, blank=True)
    bairro = models.CharField(max_length=100, blank=True)
    cidade = models.CharField(max_length=100, blank=True)
    estado = models.CharField(max_length=2, blank=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    @property
    def idade(self):
        if not self.data_nascimento:
            return None
        hoje = date.today()
        anos = hoje.year - self.data_nascimento.year
        if (hoje.month, hoje.day) < (self.data_nascimento.month, self.data_nascimento.day):
            anos -= 1
        return anos

    @property
    def nome_completo(self):
        return self.usuario.nome_completo

    def __str__(self):
        return self.nome_completo or self.usuario.email
