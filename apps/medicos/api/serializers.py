from rest_framework import serializers
from apps.medicos.models import AgendaMedico, Medico

class AgendaMedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgendaMedico
        fields = '__all__'

class MedicoSerializer(serializers.ModelSerializer):
    especialidade_nome = serializers.CharField(source='especialidade.nome', read_only=True)

    class Meta:
        model = Medico
        fields = ['id', 'nome', 'crm', 'telefone', 'email', 'especialidade', 'especialidade_nome', 'ativo', 'observacoes']
