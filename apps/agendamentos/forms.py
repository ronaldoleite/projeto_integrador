from django import forms
from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    horario_consulta = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    data_consulta = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = Agendamento
        fields = ['especialidade', 'medico', 'data_consulta', 'horario_consulta', 'observacoes']
        widgets = {
            'observacoes': forms.Textarea(attrs={'rows': 4}),
        }

    def clean(self):
        cleaned_data = super().clean()
        medico = cleaned_data.get('medico')
        especialidade = cleaned_data.get('especialidade')
        if medico and especialidade and medico.especialidade_id != especialidade.id:
            self.add_error('especialidade', 'A especialidade selecionada deve corresponder ao médico.')
        return cleaned_data


class AgendamentoAdminForm(forms.ModelForm):
    horario_consulta = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    data_consulta = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = Agendamento
        fields = ['paciente', 'medico', 'especialidade', 'data_consulta', 'horario_consulta', 'status', 'observacoes']
        widgets = {
            'observacoes': forms.Textarea(attrs={'rows': 4}),
        }
