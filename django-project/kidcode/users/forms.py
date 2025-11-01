from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True, 
        label="Email",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'tu@email.com'
        })
    )
    age_group = forms.ChoiceField(
        choices=[
            ('', 'Selecciona tu edad'),
            ('7-9', '7-9 años'),
            ('10-12', '10-12 años'),
            ('13+', '13+ años'),
        ],
        required=True,
        label="Grupo de Edad",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    parent_email = forms.EmailField(
        required=False, 
        label="Email del Padre/Tutor",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'padre@email.com'
        }),
        help_text="Requerido para niños menores de 13 años"
    )

    class Meta:
        model = User
        fields = ("username", "email", "age_group", "parent_email", "password1", "password2")
        
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Elige un nombre de usuario'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Aplicar clases Bootstrap a los campos de contraseña
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Crea una contraseña segura'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control', 
            'placeholder': 'Repite tu contraseña'
        })

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user