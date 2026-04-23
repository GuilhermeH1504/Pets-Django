from django.shortcuts import render
from .models import Pet

# Create your views here.

def lista_pets(request):
    pets = Pet.objects.all()
    return render(request, 'pets/listar_pets.html', {'pets': pets})
