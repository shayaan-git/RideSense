from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control rs-input',
            'placeholder': 'you@example.com',
            'id': 'id_email'
        })
    )
    phone = forms.CharField(
        required=False,
        max_length=15,
        widget=forms.TextInput(attrs={
            'class': 'form-control rs-input',
            'placeholder': '+91 9876543210',
        })
    )
    role = forms.ChoiceField(
        choices=[('buyer', 'Buyer - I want to buy a car'), ('seller', 'Seller - I want to sell a car')],
        widget=forms.Select(attrs={'class': 'form-select rs-input'})
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'role', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control rs-input',
            'placeholder': 'Choose a username',
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control rs-input',
            'placeholder': 'Min. 8 characters',
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control rs-input',
            'placeholder': 'Re-enter password',
        })
        for field in self.fields.values():
            field.help_text = None


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control rs-input',
            'placeholder': 'you@example.com or username',
            'id': 'id_username_login'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control rs-input',
            'placeholder': '••••••••',
            'id': 'id_password_login'
        })
