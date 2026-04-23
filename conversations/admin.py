from django.contrib import admin
from .models import Conversation
from .models import Message


# Register your models here.

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'canal', 'criado_em', 'atualizado_em')
    search_fields = ('cliente__nome', 'canal')
    list_filter = ('canal', 'criado_em', 'atualizado_em')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('conversation', 'direcao', 'conteudo', 'criado_em', 'atualizado_em')
    search_fields = ('conversation__cliente__nome', 'conversation__canal', 'conteudo')
    list_filter = ('conversation__canal', 'direcao')

