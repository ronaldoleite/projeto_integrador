from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.core.pagination import paginate_queryset
from apps.core.permissions import admin_required
from apps.pacientes.models import Paciente
from .forms import PacientePerfilForm, UsuarioAdminForm, UsuarioCadastroForm
from .models import Usuario


def cadastro_view(request):
    if request.method == 'POST':
        form = UsuarioCadastroForm(request.POST)
        if form.is_valid():
            usuario = form.save(commit=False)
            usuario.tipo_usuario = 'paciente'
            usuario.save()
            Paciente.objects.get_or_create(usuario=usuario)
            login(request, usuario)
            messages.success(request, 'Cadastro realizado com sucesso.')
            return redirect('usuarios:perfil')
    else:
        form = UsuarioCadastroForm()
    return render(request, 'site/cadastro.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('site:home')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, 'Login realizado com sucesso.')
        if form.get_user().is_admin_area():
            return redirect('dashboard:home')
        return redirect('site:home')
    return render(request, 'site/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Sessão encerrada.')
    return redirect('site:home')


@login_required
def perfil_view(request):
    paciente, _ = Paciente.objects.get_or_create(usuario=request.user)
    if request.method == 'POST':
        form = PacientePerfilForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso.')
            return redirect('usuarios:perfil')
    else:
        form = PacientePerfilForm(instance=paciente)
    return render(request, 'site/perfil.html', {'form': form, 'paciente': paciente})


@admin_required
def usuario_lista(request):
    busca = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    usuarios = Usuario.objects.all().order_by('first_name', 'last_name', 'email')
    if busca:
        usuarios = usuarios.filter(
            Q(first_name__icontains=busca) |
            Q(last_name__icontains=busca) |
            Q(email__icontains=busca)
        )
    if status in {'ativo', 'inativo'}:
        usuarios = usuarios.filter(is_active=(status == 'ativo'))
    page_obj = paginate_queryset(request, usuarios, per_page=10)
    return render(request, 'painel/usuarios/lista.html', {
        'usuarios': page_obj.object_list,
        'page_obj': page_obj,
        'busca': busca,
        'status_filtro': status,
    })


@admin_required
def usuario_criar(request):
    form = UsuarioAdminForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        usuario = form.save(commit=False)

        if not form.cleaned_data.get('password'):
            usuario.set_password('123456@Temp')

        usuario.save()

        if usuario.tipo_usuario == 'paciente':
            Paciente.objects.get_or_create(usuario=usuario)

        messages.success(request, 'Usuário cadastrado com sucesso.')
        return redirect('usuarios:lista')

    return render(request, 'painel/usuarios/form.html', {
        'form': form,
        'titulo_pagina': 'Novo usuário',
        'acao': 'Cadastrar',
    })


@admin_required
def usuario_editar(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)
    form = UsuarioAdminForm(request.POST or None, instance=usuario)
    if request.method == 'POST' and form.is_valid():
        usuario = form.save()
        if usuario.tipo_usuario == 'paciente':
            Paciente.objects.get_or_create(usuario=usuario)
        messages.success(request, 'Usuário atualizado com sucesso.')
        return redirect('usuarios:lista')
    return render(request, 'painel/usuarios/form.html', {
        'form': form,
        'titulo_pagina': 'Editar usuário',
        'acao': 'Salvar alterações',
        'usuario_obj': usuario,
    })


@admin_required
def usuario_toggle_status(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)
    if request.method == 'POST':
        usuario.is_active = not usuario.is_active
        usuario.save(update_fields=['is_active'])
        estado = 'ativado' if usuario.is_active else 'inativado'
        messages.success(request, f'Usuário {estado} com sucesso.')
    return redirect('usuarios:lista')
