from django import forms
from django.forms import ModelForm
from .models import Room

class RoomForm(ModelForm):
    topic = forms.CharField(max_length=200)

    class Meta:
        model = Room
        fields = ['name', 'description']
