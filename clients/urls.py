from django.urls import path
from .views import lista_clientes, criar_cliente

urlpatterns = [
    path('listar_clientes/', lista_clientes, name='listar_clientes'),
    path('criar_cliente/', criar_cliente, name='criar_cliente')
]