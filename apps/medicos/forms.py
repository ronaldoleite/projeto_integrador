from django import forms
from .models import AgendaMedico, Medico


class MedicoForm(forms.ModelForm):
    class Meta:
        model = Medico
        fields = ['nome', 'crm', 'telefone', 'email', 'especialidade', 'ativo', 'observacoes']
        widgets = {
            'observacoes': forms.Textarea(attrs={'rows': 4}),
        }


class AgendaMedicoForm(forms.ModelForm):
    class Meta:
        model = AgendaMedico
        fields = ['dia_semana', 'hora_inicio', 'hora_fim', 'intervalo_minutos', 'ativo']
        widgets = {
            'hora_inicio': forms.TimeInput(attrs={'type': 'time'}),
            'hora_fim': forms.TimeInput(attrs={'type': 'time'}),
        }
