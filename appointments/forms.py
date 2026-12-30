
from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'patient_name',
            'email',
            'phone',
            'preferred_date',
            'message',
        ]

        widgets = {
            'preferred_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'message': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                'Enter a valid 10-digit phone number.'
            )

        return phone
