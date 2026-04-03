from django.urls import path
from . import views

app_name = 'agendamentos'

urlpatterns = [
    path('meus/', views.meus_agendamentos, name='meus'),
    path('novo/', views.agendamento_criar, name='criar'),
    path('<int:pk>/editar/', views.agendamento_editar, name='editar'),
    path('<int:pk>/cancelar/', views.agendamento_cancelar, name='cancelar'),
    path('painel/', views.agendamento_admin_lista, name='admin_lista'),
    path('painel/<int:pk>/editar/', views.agendamento_admin_editar, name='admin_editar'),
]
