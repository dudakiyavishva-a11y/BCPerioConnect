from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def  periodontal_services(request):
    return render(request, 'periodontal_services.html')

def dental_implants(request):
    return render(request, 'dental_implants.html')

def treatment_information(request):
    return render(request, 'treatment_information.html')

def contact(request):
    return render(request, 'contact.html')

def patient_information(request):
    return render(request, 'patient_information.html')