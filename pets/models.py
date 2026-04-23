from django.db import models
import uuid
from clients.models import Cliente
# Create your models here.

class Pet(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name="pets"
    )

    nome = models.CharField(max_length=100)
    raca = models.CharField(max_length=100)
    idade = models.IntegerField(default=0)
    peso = models.DecimalField(max_digits=5, decimal_places=2)


    def __str__ (self):
        return self.nome
    
    class Meta:
        verbose_name = "Pet"
        verbose_name_plural = "Pets"
    
