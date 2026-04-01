from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Appointment, Prescription
from patients.models import Patient
from doctors.models import Doctor

@login_required
def appointment_list(request):
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    appointments = Appointment.objects.all().order_by('-appointment_date')
    if query:
        appointments = appointments.filter(patient__first_name__icontains=query) | appointments.filter(patient__last_name__icontains=query) | appointments.filter(doctor__first_name__icontains=query)
    if status_filter:
        appointments = appointments.filter(status=status_filter)
    return render(request, 'appointments/appointment_list.html', {
        'appointments': appointments,
        'query': query,
        'status_filter': status_filter,
    })

@login_required
def appointment_book(request):
    patients = Patient.objects.all()
    doctors = Doctor.objects.all()
    if request.method == 'POST':
        Appointment.objects.create(
            patient_id=request.POST['patient'],
            doctor_id=request.POST['doctor'],
            appointment_date=request.POST['appointment_date'],
            appointment_time=request.POST['appointment_time'],
            reason=request.POST['reason'],
        )
        return redirect('/appointments/')
    return render(request, 'appointments/appointment_book.html', {'patients': patients, 'doctors': doctors})

@login_required
def appointment_update_status(request, appointment_id, status):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.status = status
    appointment.save()
    return redirect('/appointments/')

@login_required
def prescription_upload(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    if request.method == 'POST':
        Prescription.objects.create(
            appointment=appointment,
            notes=request.POST['notes'],
            image=request.FILES.get('image'),
        )
        return redirect('/appointments/')
    return render(request, 'appointments/prescription_upload.html', {'appointment': appointment})