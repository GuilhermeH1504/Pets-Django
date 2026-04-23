from django.shortcuts import render, redirect
from clients.models import Cliente
from clients.form import ClienteForm

# Create your views here.

def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'clients/listar_clientes.html', {'clientes': clientes})

def criar_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form .is_valid():
            form.save()
            return redirect('listar_clientes')
        
    else:
        form = ClienteForm()
    return render(request, 'clients/criar_clientes.html', {'form': form})