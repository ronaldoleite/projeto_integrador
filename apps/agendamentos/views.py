from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.core.pagination import build_querystring, paginate_queryset
from apps.core.permissions import admin_required
from apps.especialidades.models import Especialidade
from apps.medicos.models import Medico
from apps.pacientes.models import Paciente
from .forms import AgendamentoAdminForm, AgendamentoForm
from .models import Agendamento


def _paciente_logado(usuario):
    return Paciente.objects.get_or_create(usuario=usuario)[0]


@login_required
def meus_agendamentos(request):
    paciente = _paciente_logado(request.user)
    agendamentos = paciente.agendamentos.select_related('medico__especialidade', 'especialidade').all()
    status_filtro = request.GET.get('status', '').strip()
    data_inicial = request.GET.get('data_inicial', '').strip()
    data_final = request.GET.get('data_final', '').strip()
    medico_id = request.GET.get('medico', '').strip()

    if status_filtro:
        agendamentos = agendamentos.filter(status=status_filtro)
    if data_inicial:
        agendamentos = agendamentos.filter(data_consulta__gte=data_inicial)
    if data_final:
        agendamentos = agendamentos.filter(data_consulta__lte=data_final)
    if medico_id:
        agendamentos = agendamentos.filter(medico_id=medico_id)

    medicos = Medico.objects.filter(agendamentos__paciente=paciente).distinct().order_by('nome')
    page_obj = paginate_queryset(request, agendamentos, per_page=8)
    return render(request, 'site/agendamentos/lista.html', {
        'agendamentos': page_obj.object_list,
        'page_obj': page_obj,
        'status_filtro': status_filtro,
        'data_inicial': data_inicial,
        'data_final': data_final,
        'medico_filtro': medico_id,
        'medicos': medicos,
        'querystring': build_querystring(request, exclude=['page']),
    })


@login_required
def agendamento_criar(request):
    paciente = _paciente_logado(request.user)
    form = AgendamentoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        agendamento = form.save(commit=False)
        agendamento.paciente = paciente
        agendamento.status = 'agendado'
        try:
            agendamento.full_clean()
            agendamento.save()
        except Exception as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, 'Consulta agendada com sucesso.')
            return redirect('agendamentos:meus')
    return render(request, 'site/agendamentos/form.html', {
        'form': form,
        'titulo_pagina': 'Novo agendamento',
        'acao': 'Agendar consulta',
    })


@login_required
def agendamento_editar(request, pk):
    paciente = _paciente_logado(request.user)
    agendamento = get_object_or_404(Agendamento, pk=pk, paciente=paciente)
    form = AgendamentoForm(request.POST or None, instance=agendamento)
    if request.method == 'POST' and form.is_valid():
        agendamento = form.save(commit=False)
        agendamento.paciente = paciente
        try:
            agendamento.full_clean()
            agendamento.save()
        except Exception as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, 'Agendamento atualizado com sucesso.')
            return redirect('agendamentos:meus')
    return render(request, 'site/agendamentos/form.html', {
        'form': form,
        'titulo_pagina': 'Editar agendamento',
        'acao': 'Salvar alterações',
        'agendamento': agendamento,
    })


@login_required
def agendamento_cancelar(request, pk):
    paciente = _paciente_logado(request.user)
    agendamento = get_object_or_404(Agendamento, pk=pk, paciente=paciente)
    if request.method == 'POST':
        agendamento.status = 'cancelado'
        agendamento.save(update_fields=['status', 'atualizado_em'])
        messages.success(request, 'Agendamento cancelado com sucesso.')
        return redirect('agendamentos:meus')
    return render(request, 'site/agendamentos/cancelar.html', {'agendamento': agendamento})


@admin_required
def agendamento_admin_lista(request):
    agendamentos = Agendamento.objects.select_related(
        'paciente__usuario', 'medico__especialidade', 'especialidade'
    ).all()
    busca = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    data_inicial = request.GET.get('data_inicial', '').strip()
    data_final = request.GET.get('data_final', '').strip()
    medico_id = request.GET.get('medico', '').strip()
    especialidade_id = request.GET.get('especialidade', '').strip()

    if busca:
        agendamentos = agendamentos.filter(
            Q(paciente__usuario__first_name__icontains=busca) |
            Q(paciente__usuario__last_name__icontains=busca) |
            Q(paciente__usuario__email__icontains=busca) |
            Q(medico__nome__icontains=busca) |
            Q(especialidade__nome__icontains=busca)
        )
    if status:
        agendamentos = agendamentos.filter(status=status)
    if data_inicial:
        agendamentos = agendamentos.filter(data_consulta__gte=data_inicial)
    if data_final:
        agendamentos = agendamentos.filter(data_consulta__lte=data_final)
    if medico_id:
        agendamentos = agendamentos.filter(medico_id=medico_id)
    if especialidade_id:
        agendamentos = agendamentos.filter(especialidade_id=especialidade_id)

    page_obj = paginate_queryset(request, agendamentos, per_page=10)
    return render(request, 'painel/agendamentos/lista.html', {
        'agendamentos': page_obj.object_list,
        'page_obj': page_obj,
        'busca': busca,
        'status_filtro': status,
        'data_inicial': data_inicial,
        'data_final': data_final,
        'medico_filtro': medico_id,
        'especialidade_filtro': especialidade_id,
        'medicos': Medico.objects.filter(ativo=True).order_by('nome'),
        'especialidades': Especialidade.objects.filter(ativo=True).order_by('nome'),
        'querystring': build_querystring(request, exclude=['page']),
    })


@admin_required
def agendamento_admin_editar(request, pk):
    agendamento = get_object_or_404(Agendamento.objects.select_related('paciente__usuario', 'medico'), pk=pk)
    form = AgendamentoAdminForm(request.POST or None, instance=agendamento)
    if request.method == 'POST' and form.is_valid():
        agendamento = form.save(commit=False)
        try:
            agendamento.full_clean()
            agendamento.save()
        except Exception as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, 'Agendamento atualizado com sucesso.')
            return redirect('agendamentos:admin_lista')
    return render(request, 'painel/agendamentos/form.html', {
        'form': form,
        'titulo_pagina': 'Editar agendamento',
        'acao': 'Salvar alterações',
        'agendamento': agendamento,
    })
