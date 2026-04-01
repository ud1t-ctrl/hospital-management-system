from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Patient

@login_required
def patient_list(request):
    query = request.GET.get('q', '')
    patients = Patient.objects.all()
    if query:
        patients = patients.filter(first_name__icontains=query) | patients.filter(last_name__icontains=query) | patients.filter(phone__icontains=query)
    return render(request, 'patients/patient_list.html', {'patients': patients, 'query': query})

@login_required
def patient_register(request):
    if request.method == 'POST':
        Patient.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            date_of_birth=request.POST['date_of_birth'],
            gender=request.POST['gender'],
            phone=request.POST['phone'],
            email=request.POST['email'],
            blood_group=request.POST['blood_group'],
            address=request.POST['address'],
        )
        return redirect('/patients/')
    return render(request, 'patients/patient_register.html')

@login_required
def patient_detail(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    appointments = patient.appointment_set.all().order_by('-appointment_date')
    return render(request, 'patients/patient_detail.html', {'patient': patient, 'appointments': appointments})

@login_required
def patient_edit(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        patient.first_name = request.POST['first_name']
        patient.last_name = request.POST['last_name']
        patient.date_of_birth = request.POST['date_of_birth']
        patient.gender = request.POST['gender']
        patient.phone = request.POST['phone']
        patient.email = request.POST['email']
        patient.blood_group = request.POST['blood_group']
        patient.address = request.POST['address']
        patient.save()
        return redirect('/patients/')
    return render(request, 'patients/patient_edit.html', {'patient': patient})

@login_required
def patient_delete(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    patient.delete()
    return redirect('/patients/')