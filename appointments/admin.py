from django.contrib import admin
from .models import Appointment 

# Register your models here.

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('pet', 'data_hora', 'tipo', 'status')
    list_filter = ('tipo', 'status')
    search_fields = ('pet__nome', 'pet__cliente__nome')
