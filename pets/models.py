from django.db import models
import uuid
from clients.models import Clientes
# Create your models here.

class Pets(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    Clientes = models.ForeignKey(
        Clientes,
        on_delete=models.CASCADE,
        RELATED_NAME ="pets"
    )

    nome = models.CharField(max_length=100)
    raca = models.CharField(max_length=100)
    idade = models.IntegerField(default=0)
    peso = models.DecimalField(max_digits=5, decimal_places=2)


    def __str__ (self):
        return self.nome
    
