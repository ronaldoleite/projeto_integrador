from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import UsuarioManager

class Usuario(AbstractUser):
    TIPO_SUPERADMIN = 'superadmin'
    TIPO_ADMIN = 'admin'
    TIPO_PACIENTE = 'paciente'

    TIPOS_USUARIO = (
        (TIPO_SUPERADMIN, 'Super Administrador'),
        (TIPO_ADMIN, 'Administrador'),
        (TIPO_PACIENTE, 'Paciente'),
    )

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    tipo_usuario = models.CharField(max_length=20, choices=TIPOS_USUARIO, default=TIPO_PACIENTE)
    telefone = models.CharField(max_length=20, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    objects = UsuarioManager()

    @property
    def nome_completo(self):
        return f'{self.first_name} {self.last_name}'.strip()

    def __str__(self):
        return self.nome_completo or self.email

    def is_admin_area(self):
        return self.tipo_usuario in {self.TIPO_SUPERADMIN, self.TIPO_ADMIN}
