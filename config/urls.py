from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from apps.core import views as core_views

urlpatterns = [
    path('admin-django/', admin.site.urls),
    path('', core_views.home, name='home'),
    path('site/', include(('apps.core.urls', 'site'), namespace='site')),
    path('usuarios/', include(('apps.usuarios.urls', 'usuarios'), namespace='usuarios')),
    path('painel/', include(('apps.dashboard.urls', 'dashboard'), namespace='dashboard')),
    path('painel/especialidades/', include(('apps.especialidades.urls', 'especialidades'), namespace='especialidades')),
    path('painel/medicos/', include(('apps.medicos.urls', 'medicos'), namespace='medicos')),
    path('agendamentos/', include(('apps.agendamentos.urls', 'agendamentos'), namespace='agendamentos')),
    path('api/usuarios/', include(('apps.usuarios.api.urls', 'api_usuarios'), namespace='api_usuarios')),
    path('api/especialidades/', include(('apps.especialidades.api.urls', 'api_especialidades'), namespace='api_especialidades')),
    path('api/medicos/', include(('apps.medicos.api.urls', 'api_medicos'), namespace='api_medicos')),
    path('api/agendamentos/', include(('apps.agendamentos.api.urls', 'api_agendamentos'), namespace='api_agendamentos')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
