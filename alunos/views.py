from django.shortcuts import render, get_object_or_404, redirect
from .models import Aluno
from django import forms
from django.contrib import messages
class AlunoForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ['nome', 'matricula']
def lista_alunos(request):
    alunos = Aluno.objects.all().order_by('nome')
    return render(request, 'alunos/lista.html', {'alunos': alunos})
def criar_aluno(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aluno criado com sucesso!')
            return redirect('alunos:lista')
    else:
        form = AlunoForm()
    return render(request, 'alunos/aluno_form.html', {'form': form, 'titulo': 'Novo Aluno'})
def detalhe_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    return render(request, 'alunos/aluno_detalhe.html', {'aluno': aluno})
def editar_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    if request.method == 'POST':
        form = AlunoForm(request.POST, instance=aluno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aluno atualizado com sucesso!')
            return redirect('alunos:detalhe', pk=aluno.pk)
    else:
        form = AlunoForm(instance=aluno)
    return render(request, 'alunos/aluno_form.html', {'form': form, 'titulo': 'Editar Aluno'})
def excluir_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    if request.method == 'POST':
        aluno.delete()
        messages.success(request, 'Aluno excluído com sucesso!')
        return redirect('alunos:lista')
    return render(request, 'alunos/aluno_confirm_delete.html', {'aluno': aluno})