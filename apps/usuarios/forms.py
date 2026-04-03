from uuid import uuid4
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.utils.text import slugify
from .models import Usuario
from apps.pacientes.models import Paciente


# class UsuarioCadastroForm(UserCreationForm):
#     class Meta:
#         model = Usuario
#         fields = ('first_name', 'last_name', 'email')
class UsuarioCadastroForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = ('first_name', 'last_name', 'email')

    def gerar_username(self, usuario: Usuario) -> str:
        nome_base = f'{usuario.first_name} {usuario.last_name}'.strip()
        base = slugify(nome_base)

        if not base and usuario.email:
            base = slugify(usuario.email.split('@')[0])

        if not base:
            base = 'usuario'

        username = base

        while Usuario.objects.filter(username=username).exclude(pk=usuario.pk).exists():
            username = f'{base}-{uuid4().hex[:6]}'

        return username

    def save(self, commit=True):
        usuario = super().save(commit=False)

        if not usuario.username or not usuario.username.strip():
            usuario.username = self.gerar_username(usuario)

        if commit:
            usuario.save()

        return usuario


class PacientePerfilForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = [
            'data_nascimento', 'sexo', 'telefone', 'cpf', 'cep',
            'rua', 'numero', 'complemento', 'bairro', 'cidade', 'estado'
        ]
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
        }


class UsuarioAdminForm(forms.ModelForm):
    password = forms.CharField(label='Senha', widget=forms.PasswordInput, required=False)

    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'telefone', 'tipo_usuario', 'is_active']

    def gerar_username(self, usuario: Usuario) -> str:
        nome_base = f'{usuario.first_name} {usuario.last_name}'.strip()
        base = slugify(nome_base)

        if not base and usuario.email:
            base = slugify(usuario.email.split('@')[0])

        if not base:
            base = 'usuario'

        username = base

        while Usuario.objects.filter(username=username).exclude(pk=usuario.pk).exists():
            username = f'{base}-{uuid4().hex[:6]}'

        return username

    def save(self, commit=True):
        usuario = super().save(commit=False)

        if not usuario.username or not usuario.username.strip():
            usuario.username = self.gerar_username(usuario)

        senha = self.cleaned_data.get('password')
        if senha:
            usuario.set_password(senha)

        if commit:
            usuario.save()

        return usuario