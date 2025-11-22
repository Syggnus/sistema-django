from django.db import models

class Curso(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = 'Curso'
        verbose_name_plural = 'Cursos'


class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    sobrenome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    cursos = models.ManyToManyField(Curso, related_name='alunos', blank=True)

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"

    class Meta:
        verbose_name = 'Aluno'
        verbose_name_plural = 'Alunos'