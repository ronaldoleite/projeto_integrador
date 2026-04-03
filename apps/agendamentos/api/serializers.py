from rest_framework import serializers
from apps.agendamentos.models import Agendamento

class AgendamentoSerializer(serializers.ModelSerializer):
    paciente_nome = serializers.CharField(source='paciente.nome_completo', read_only=True)
    medico_nome = serializers.CharField(source='medico.nome', read_only=True)
    especialidade_nome = serializers.CharField(source='especialidade.nome', read_only=True)

    class Meta:
        model = Agendamento
        fields = [
            'id', 'paciente', 'paciente_nome', 'medico', 'medico_nome',
            'especialidade', 'especialidade_nome', 'data_consulta', 'horario_consulta',
            'status', 'observacoes', 'criado_em', 'atualizado_em'
        ]

    def validate(self, attrs):
        medico = attrs.get('medico', getattr(self.instance, 'medico', None))
        especialidade = attrs.get('especialidade', getattr(self.instance, 'especialidade', None))
        if medico and especialidade and medico.especialidade_id != especialidade.id:
            raise serializers.ValidationError('A especialidade informada não corresponde ao médico.')
        return attrs
