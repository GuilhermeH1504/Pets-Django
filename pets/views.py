from django.shortcuts import render
from .models import Pets

# Create your views here.

def listar_pets(request):
    pet = Pets.objects.all()
    return render(request, 'pets/listar_pets.html', {'pets': pet})

