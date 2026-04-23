from django.db import models
from clients.models import Cliente 
# Create your models here.


class Conversation(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name='conversations'
    )

    canal = models.CharField(max_length=100)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__ (self):
        return f"{self.cliente.nome}"
    
class Message(models.Model):
    DIRECAO_CHOICE = [
        ('entrada', 'Entrada'),
        ('saida', 'Saida')
    ]

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    direcao = models.CharField(max_length=10, choices=DIRECAO_CHOICE)
    conteudo = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__ (self):
        return f"{self.direcao} - {self.conteudo[:30]}"