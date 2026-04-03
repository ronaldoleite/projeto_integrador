from django.contrib import admin
from .models import AgendaMedico, Medico

class AgendaInline(admin.TabularInline):
    model = AgendaMedico
    extra = 1

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'crm', 'especialidade', 'ativo')
    search_fields = ('nome', 'crm')
    list_filter = ('especialidade', 'ativo')
    inlines = [AgendaInline]
