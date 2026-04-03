from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.core.pagination import paginate_queryset
from apps.core.permissions import admin_required
from .forms import EspecialidadeForm
from .models import Especialidade


@admin_required
def especialidade_lista(request):
    busca = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    especialidades = Especialidade.objects.all()
    if busca:
        especialidades = especialidades.filter(Q(nome__icontains=busca) | Q(descricao__icontains=busca))
    if status in {'ativo', 'inativo'}:
        especialidades = especialidades.filter(ativo=(status == 'ativo'))
    page_obj = paginate_queryset(request, especialidades.order_by('nome'), per_page=10)
    return render(request, 'painel/especialidades/lista.html', {
        'page_obj': page_obj,
        'especialidades': page_obj.object_list,
        'busca': busca,
        'status_filtro': status,
    })


@admin_required
def especialidade_criar(request):
    form = EspecialidadeForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Especialidade cadastrada com sucesso.')
        return redirect('especialidades:lista')
    return render(request, 'painel/especialidades/form.html', {
        'form': form,
        'titulo_pagina': 'Nova especialidade',
        'acao': 'Cadastrar',
    })


@admin_required
def especialidade_editar(request, pk):
    especialidade = get_object_or_404(Especialidade, pk=pk)
    form = EspecialidadeForm(request.POST or None, instance=especialidade)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Especialidade atualizada com sucesso.')
        return redirect('especialidades:lista')
    return render(request, 'painel/especialidades/form.html', {
        'form': form,
        'titulo_pagina': 'Editar especialidade',
        'acao': 'Salvar alterações',
    })


@admin_required
def especialidade_toggle_status(request, pk):
    especialidade = get_object_or_404(Especialidade, pk=pk)
    if request.method == 'POST':
        especialidade.ativo = not especialidade.ativo
        especialidade.save(update_fields=['ativo'])
        estado = 'ativada' if especialidade.ativo else 'inativada'
        messages.success(request, f'Especialidade {estado} com sucesso.')
    return redirect('especialidades:lista')
