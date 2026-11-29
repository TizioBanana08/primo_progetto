from django import forms
from .models import Contatto
'''
Classe con modello definito all'interno manualmente
class FormContatto(forms.Form):
    nome=forms.CharField()
    cognome = forms.CharField()
    email = forms.EmailField()
    contenuto = forms.CharField(widget=forms.Textarea(attrs={"placeholder":"Area Testuale! Scrivi pure!"}))
'''
#Classe con modello generato da un modello Django
class FormContatto(forms.ModelForm):
    class Meta:
        model = Contatto
        fields= "__all__"