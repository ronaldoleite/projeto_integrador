from django.urls import path
from . import views

app_name = 'especialidades'

urlpatterns = [
    path('', views.especialidade_lista, name='lista'),
    path('novo/', views.especialidade_criar, name='criar'),
    path('<int:pk>/editar/', views.especialidade_editar, name='editar'),
    path('<int:pk>/status/', views.especialidade_toggle_status, name='toggle_status'),
]
