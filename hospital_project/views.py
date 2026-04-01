from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from billing.models import Bill

@login_required
def dashboard(request):
    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.count()
    total_appointments = Appointment.objects.count()
    total_bills = Bill.objects.count()
    pending_bills = Bill.objects.filter(status='Pending').count()
    scheduled_appointments = Appointment.objects.filter(status='Scheduled').count()
    recent_patients = Patient.objects.order_by('-registered_on')[:5]
    recent_appointments = Appointment.objects.order_by('-created_on')[:5]

    context = {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'total_bills': total_bills,
        'pending_bills': pending_bills,
        'scheduled_appointments': scheduled_appointments,
        'recent_patients': recent_patients,
        'recent_appointments': recent_appointments,
    }
    return render(request, 'dashboard.html', context)