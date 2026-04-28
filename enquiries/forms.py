from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control rs-input',
                'rows': 4,
                'placeholder': 'Hi, I am interested in this car. Can you share more details?',
            })
        }
        labels = {'message': 'Your Message'}
