from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path('sair/', views.logout_view, name='logout'),
    path('perfil/', views.perfil_view, name='perfil'),
    path('painel/', views.usuario_lista, name='lista'),
    path('painel/novo/', views.usuario_criar, name='criar'),
    path('painel/<int:pk>/editar/', views.usuario_editar, name='editar'),
    path('painel/<int:pk>/status/', views.usuario_toggle_status, name='toggle_status'),
]
