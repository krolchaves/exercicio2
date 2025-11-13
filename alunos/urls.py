from django.urls import path
from . import views
app_name = 'alunos'
urlpatterns = [
    path('', views.lista_alunos, name='lista'),
    path('novo/', views.criar_aluno, name='novo'),
    path('<int:pk>/', views.detalhe_aluno, name='detalhe'),
    path('<int:pk>/editar/', views.editar_aluno, name='editar'),
    path('<int:pk>/excluir/', views.excluir_aluno, name='excluir'),
]