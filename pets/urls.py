from django.urls import path
from .views import lista_pets

urlpatterns = [
    path('listar_pets/', lista_pets, name='listar_pets')
]