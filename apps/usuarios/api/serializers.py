from rest_framework import serializers
from apps.pacientes.models import Paciente
from apps.usuarios.models import Usuario

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'first_name', 'last_name', 'email', 'telefone', 'tipo_usuario']

class PacienteSerializer(serializers.ModelSerializer):
    idade = serializers.IntegerField(read_only=True)

    class Meta:
        model = Paciente
        fields = [
            'id', 'data_nascimento', 'idade', 'sexo', 'telefone', 'cpf', 'cep',
            'rua', 'numero', 'complemento', 'bairro', 'cidade', 'estado'
        ]
