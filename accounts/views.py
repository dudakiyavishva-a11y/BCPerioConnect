from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils.dateparse import parse_date

from .models import UserProfile
from patient_records.models import Patient


def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone', '').strip()
        date_of_birth = request.POST.get('date_of_birth', '')
        gender = request.POST.get('gender', '')
        address = request.POST.get('address', '').strip()
        emergency_contact = request.POST.get('emergency_contact', '').strip()
        medical_history = request.POST.get('medical_history', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        errors = {}

        if not full_name:
            errors['full_name'] = 'Please enter your full name.'

        if not email:
            errors['email'] = 'Please enter your email.'
        elif User.objects.filter(email__iexact=email).exists():
            errors['email'] = 'This email is already registered.'

        if not phone.isdigit() or len(phone) != 10:
            errors['phone'] = 'Enter a valid 10-digit phone number.'

        dob = parse_date(date_of_birth)
        if not dob:
            errors['date_of_birth'] = 'Please enter a valid date of birth.'

        if gender not in ['male', 'female', 'other']:
            errors['gender'] = 'Please select your gender.'

        if not address:
            errors['address'] = 'Please enter your address.'

        if not emergency_contact.isdigit() or len(emergency_contact) != 10:
            errors['emergency_contact'] = 'Enter a valid 10-digit emergency contact.'

        if not password:
            errors['password'] = 'Please enter a password.'
        elif password != confirm_password:
            errors['confirm_password'] = 'Passwords do not match.'
        else:
            try:
                validate_password(password)
            except ValidationError as error:
                errors['password'] = ' '.join(error.messages)

        if not errors:
            try:
                with transaction.atomic():
                    user = User.objects.create_user(
                        username=email,
                        email=email,
                        password=password
                    )

                    UserProfile.objects.create(
                        user=user,
                        role='patient',
                        phone=phone
                    )

                    Patient.objects.create(
                        user=user,
                        full_name=full_name,
                        date_of_birth=dob,
                        gender=gender,
                        phone=phone,
                        address=address,
                        emergency_contact=emergency_contact,
                        medical_history=medical_history
                    )

                messages.success(
                    request,
                    'Registration successful! Please login.'
                )
                return redirect('accounts:login')

            except Exception:
                errors['general'] = (
                    'Registration could not be completed. Please try again.'
                )

        return render(request, 'accounts/register.html', {
            'errors': errors,
            'form_data': request.POST
        })

    return render(request, 'accounts/register.html')


def patient_login(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            if hasattr(user, 'profile') and user.profile.role == 'patient':
                login(request, user)
                return redirect('home')

        messages.error(request, 'Invalid email or password.')

    return render(request, 'accounts/login.html')


def patient_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('home')
