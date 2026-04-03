from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    model = Usuario
    list_display = ('email', 'first_name', 'last_name', 'tipo_usuario', 'is_active')
    list_filter = ('tipo_usuario', 'is_active', 'is_staff')
    ordering = ('email',)
    search_fields = ('email', 'first_name', 'last_name')
    fieldsets = UserAdmin.fieldsets + (
        ('Informações adicionais', {'fields': ('tipo_usuario', 'telefone', 'criado_em', 'atualizado_em')}),
    )
    readonly_fields = ('criado_em', 'atualizado_em')
