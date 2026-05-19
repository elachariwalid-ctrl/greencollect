from django import forms
from .models import Dechet, TypeDechet, SiteCollecte,Notification


class DechetForm(forms.ModelForm):
    class Meta:
        model = Dechet
        fields = ['type_dechet', 'quantite', 'site_collecte', 'date_ramassage']
        widgets = {
            'date_ramassage': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'type_dechet': forms.Select(attrs={'class': 'form-select'}),
            'site_collecte': forms.Select(attrs={'class': 'form-select'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0'}),
        }
        labels = {
            'type_dechet': 'Type de déchet',
            'quantite': 'Quantité (kg)',
            'site_collecte': 'Site de collecte',
            'date_ramassage': 'Date de ramassage',
        }


class FiltreForm(forms.Form):
    site = forms.ModelChoiceField(
        queryset=SiteCollecte.objects.all(),
        required=False,
        empty_label="Tous les sites",
        label="Site de collecte",
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    type_dechet = forms.ModelChoiceField(
        queryset=TypeDechet.objects.all(),
        required=False,
        empty_label="Tous les types",
        label="Type de déchet",
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    quantite_min = forms.FloatField(
        required=False,
        label="Quantité minimale (kg)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'ex: 500'}),
    )
    date_debut = forms.DateField(
        required=False,
        label="Date de début",
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
    )
    date_fin = forms.DateField(
        required=False,
        label="Date de fin",
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
 
    )

class NotificationForm(forms.ModelForm):
    notifications=forms.CharField(max_length=100)

    class Meta:
        model = Notification
        fields = ['notifications']