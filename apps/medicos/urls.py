from django.urls import path
from . import views

app_name = 'medicos'

urlpatterns = [
    path('', views.medico_lista, name='lista'),
    path('novo/', views.medico_criar, name='criar'),
    path('<int:pk>/editar/', views.medico_editar, name='editar'),
    path('<int:pk>/status/', views.medico_toggle_status, name='toggle_status'),
    path('<int:medico_id>/agendas/', views.agenda_lista, name='agenda_lista'),
    path('<int:medico_id>/agendas/nova/', views.agenda_criar, name='agenda_criar'),
    path('agendas/<int:pk>/editar/', views.agenda_editar, name='agenda_editar'),
]
