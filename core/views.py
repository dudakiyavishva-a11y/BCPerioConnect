
from django.shortcuts import render
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import ContactEnquiry


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def periodontal_services(request):
    return render(request, 'periodontal_services.html')


def dental_implants(request):
    return render(request, 'dental_implants.html')


def treatment_information(request):
    return render(request, 'treatment_information.html')


def contact(request):
    errors = {}
    success = False

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if not full_name:
            errors['full_name'] = 'Please enter your name.'

        if not email:
            errors['email'] = 'Please enter your email.'
        else:
            try:
                validate_email(email)
            except ValidationError:
                errors['email'] = 'Enter a valid email address.'

        if not phone.isdigit() or len(phone) != 10:
            errors['phone'] = 'Enter a valid 10-digit phone number.'

        if not subject:
            errors['subject'] = 'Please enter a subject.'

        if not message:
            errors['message'] = 'Please enter your message.'

        if not errors:
            ContactEnquiry.objects.create(
                full_name=full_name,
                email=email,
                phone=phone,
                subject=subject,
                message=message
            )
            success = True

    return render(request, 'contact.html', {
        'errors': errors,
        'success': success
    })


def patient_information(request):
    return render(request, 'patient_information.html')
