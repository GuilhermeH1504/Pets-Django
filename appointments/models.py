from django.db import models
from pets.models import Pet

# Create your models here.

class Appointment(models.Model):
    STATUS_CHOICES = [
        ("pendente", "Pendente"),
        ("confirmado", "Confirmado"),
        ("concluido", "Concluído"),
        ("cancelado", "Cancelado"),
    ]

    TIPO_CHOICES = [
        ("consulta", "Consulta"),
        ("vacina", "Vacina"),
        ("banho", "Banho"),
        ("tosa", "Tosa"),
        ("retorno", "Retorno"),
    ]
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="appointments")
    data_hora = models.DateTimeField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pendente")
    observacoes = models.TextField(blank=True)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em =models.DateTimeField(auto_now=True)

    def __str__ (self):
        return f"{self.pet.nome} - {self.tipo} - {self.data_hora}"