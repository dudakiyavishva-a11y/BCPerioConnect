
from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'patient_name',
        'email',
        'phone',
        'preferred_date',
        'status',
        'created_at',
    )

    list_filter = ('status', 'preferred_date')

    search_fields = ('patient_name', 'email', 'phone')

    list_editable = ('status',)
