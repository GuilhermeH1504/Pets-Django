from django.db import models

# Create your models here.


class DashBoard(models.Model):
    resumo = models.TextField()
    quantidade_clientes = models.IntegerField(default=0)
    quantidade_pets = models.IntegerField(default=0)
    consultas_dia = models.IntegerField(default=0)

    def __str__ (self):
        return self.resumo
