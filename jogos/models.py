from django.db import models


class Jogo(models.Model):
    titulo = models.CharField(max_length=150)
    plataforma = models.CharField(max_length=80)
    ano = models.IntegerField()
    concluido = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo
