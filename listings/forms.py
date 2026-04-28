from django import forms
from .models import Listing

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = [
            'title', 'brand', 'model', 'year', 'mileage',
            'fuel_type', 'transmission', 'price', 'location',
            'description', 'image_url', 'status'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'e.g. 2019 Maruti Swift VXI in excellent condition'
            }),
            'brand': forms.TextInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'e.g. Maruti, Honda, Toyota'
            }),
            'model': forms.TextInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'e.g. Swift, Creta'
            }),
            'year': forms.NumberInput(attrs={
                'class': 'form-control rs-input',
                'min': 1990, 'max': 2025
            }),
            'mileage': forms.NumberInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'e.g. 45000'
            }),
            'fuel_type': forms.Select(attrs={'class': 'form-select rs-input'}),
            'transmission': forms.Select(attrs={'class': 'form-select rs-input'}),
            'price': forms.NumberInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'Amount in ₹ (e.g. 450000)'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'e.g. Mumbai, Delhi'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control rs-input',
                'rows': 4,
                'placeholder': "Describe your vehicle's condition, features, service history..."
            }),
            'image_url': forms.URLInput(attrs={
                'class': 'form-control rs-input',
                'placeholder': 'https://...'
            }),
            'status': forms.Select(attrs={'class': 'form-select rs-input'}),
        }
