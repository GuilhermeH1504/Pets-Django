from django.contrib import admin
from .models import Pet

# Register your models here.

@admin.register(Pet)
class PetsAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cliente', 'raca', 'idade', 'peso')
    search_fields = ('nome', 'raca', "cliente__nome")