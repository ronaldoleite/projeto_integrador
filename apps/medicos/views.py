from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.core.pagination import paginate_queryset
from apps.core.permissions import admin_required
from .forms import AgendaMedicoForm, MedicoForm
from .models import AgendaMedico, Medico


@admin_required
def medico_lista(request):
    busca = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    medicos = Medico.objects.select_related('especialidade').all()
    if busca:
        medicos = medicos.filter(
            Q(nome__icontains=busca) |
            Q(crm__icontains=busca) |
            Q(especialidade__nome__icontains=busca)
        )
    if status in {'ativo', 'inativo'}:
        medicos = medicos.filter(ativo=(status == 'ativo'))
    page_obj = paginate_queryset(request, medicos.order_by('nome'), per_page=10)
    return render(request, 'painel/medicos/lista.html', {
        'medicos': page_obj.object_list,
        'page_obj': page_obj,
        'busca': busca,
        'status_filtro': status,
    })


@admin_required
def medico_criar(request):
    form = MedicoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        medico = form.save()
        messages.success(request, 'Médico cadastrado com sucesso.')
        return redirect('medicos:agenda_lista', medico_id=medico.id)
    return render(request, 'painel/medicos/form.html', {
        'form': form,
        'titulo_pagina': 'Novo médico',
        'acao': 'Cadastrar',
    })


@admin_required
def medico_editar(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    form = MedicoForm(request.POST or None, instance=medico)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Médico atualizado com sucesso.')
        return redirect('medicos:lista')
    return render(request, 'painel/medicos/form.html', {
        'form': form,
        'titulo_pagina': 'Editar médico',
        'acao': 'Salvar alterações',
        'medico': medico,
    })


@admin_required
def medico_toggle_status(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    if request.method == 'POST':
        medico.ativo = not medico.ativo
        medico.save(update_fields=['ativo'])
        estado = 'ativado' if medico.ativo else 'inativado'
        messages.success(request, f'Médico {estado} com sucesso.')
    return redirect('medicos:lista')


@admin_required
def agenda_lista(request, medico_id):
    medico = get_object_or_404(Medico.objects.select_related('especialidade'), pk=medico_id)
    agendas = medico.agendas.all().order_by('dia_semana', 'hora_inicio')
    return render(request, 'painel/medicos/agendas.html', {
        'medico': medico,
        'agendas': agendas,
    })


@admin_required
def agenda_criar(request, medico_id):
    medico = get_object_or_404(Medico, pk=medico_id)
    form = AgendaMedicoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        agenda = form.save(commit=False)
        agenda.medico = medico
        agenda.save()
        messages.success(request, 'Agenda cadastrada com sucesso.')
        return redirect('medicos:agenda_lista', medico_id=medico.id)
    return render(request, 'painel/medicos/agenda_form.html', {
        'form': form,
        'medico': medico,
        'titulo_pagina': 'Nova agenda do médico',
        'acao': 'Cadastrar agenda',
    })


@admin_required
def agenda_editar(request, pk):
    agenda = get_object_or_404(AgendaMedico.objects.select_related('medico'), pk=pk)
    form = AgendaMedicoForm(request.POST or None, instance=agenda)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Agenda atualizada com sucesso.')
        return redirect('medicos:agenda_lista', medico_id=agenda.medico_id)
    return render(request, 'painel/medicos/agenda_form.html', {
        'form': form,
        'medico': agenda.medico,
        'titulo_pagina': 'Editar agenda do médico',
        'acao': 'Salvar agenda',
    })
