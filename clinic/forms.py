from django import forms
from .models import Appointment
from django.utils import timezone


class AppointmentForm(forms.ModelForm):
    preferred_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'min': str(timezone.now().date())}),
        label='Preferred Date'
    )

    class Meta:
        model = Appointment
        fields = ['name', 'phone', 'email', 'service', 'preferred_date', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Full Name'}),
            'phone': forms.TextInput(attrs={'placeholder': '+91 XXXXX XXXXX'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your concern (optional)'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        self.fields['email'].required = False
        self.fields['message'].required = False
