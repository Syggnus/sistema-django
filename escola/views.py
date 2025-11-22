from django.shortcuts import render
from .models import Aluno, Curso

def listar_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'escola/alunos.html', {'alunos': alunos})

def listar_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'escola/cursos.html', {'cursos': cursos})

def home(request):
    return render(request, 'escola/home.html')