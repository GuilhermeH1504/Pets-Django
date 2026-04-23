from django import forms
from .models import Cliente

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome', 'email', 'telefone', 'endereco', 'data_nascimento']
        widgets = {
            'nome':forms.TextInput(attrs={'class':'form-control', 'placeholder':'Nome do cliente'}),
            'email':forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Email do cliente'}),
            'telefone':forms.TextInput(attrs={'class':'form-control', 'placeholder':'Telefone do cliente'}),
            'endereco':forms.TextInput(attrs={'class':'form-control', 'placeholder':'Endereço do cliente'}),
            'data_nascimento':forms.DateInput(attrs={'class':'form-control', 'placeholder':'Data de nascimento do cliente'}),
        }
        labels = {
            'nome': 'Nome completo',
            'data_nascimento': 'Data de nascimento',
            'endereco': 'Endereço',
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if '@' not in email:
            raise forms.ValidationError("Email inválido")
        return email
        
    def clean_telefone(self):
        telefone = self.cleaned_data.get('telefone')
        
        if len(telefone) < 10 or not telefone.isdigit():
            raise forms.ValidationError('telefone invalido')
        return telefone
        