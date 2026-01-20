from django import forms
from .models import Modifications, Race

class ModificationsForm(forms.ModelForm):
    class Meta:
        model = Modifications
        fields = ['date', 'part', 'price']
        widgets = {
            'date': forms.DateInput(
                format=('%Y-%m-%d'),
                attrs={
                    'placeholder': 'Select a date',
                    'type': 'date'
                }
            ),
        }

class RaceForm(forms.ModelForm):
    class Meta:
        model = Race
        fields =[ 'date', 'race_type', 'duration']
        widgets = {
            'date': forms.DateInput(
                format=('%Y-%m-%d'),
                attrs={
                    'placeholder': 'Select a date',
                    'type': 'date'
                }
            ),
        }
