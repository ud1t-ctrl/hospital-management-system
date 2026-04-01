from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Doctor

@login_required
def doctor_list(request):
    query = request.GET.get('q', '')
    doctors = Doctor.objects.all()
    if query:
        doctors = doctors.filter(first_name__icontains=query) | doctors.filter(last_name__icontains=query) | doctors.filter(specialization__icontains=query)
    return render(request, 'doctors/doctor_list.html', {'doctors': doctors, 'query': query})

@login_required
def doctor_add(request):
    if request.method == 'POST':
        Doctor.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            specialization=request.POST['specialization'],
            phone=request.POST['phone'],
            email=request.POST['email'],
            experience_years=request.POST['experience_years'],
        )
        return redirect('/doctors/')
    return render(request, 'doctors/doctor_add.html')

@login_required
def doctor_edit(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == 'POST':
        doctor.first_name = request.POST['first_name']
        doctor.last_name = request.POST['last_name']
        doctor.specialization = request.POST['specialization']
        doctor.phone = request.POST['phone']
        doctor.email = request.POST['email']
        doctor.experience_years = request.POST['experience_years']
        doctor.available = request.POST.get('available') == '1'
        doctor.save()
        return redirect('/doctors/')
    return render(request, 'doctors/doctor_edit.html', {'doctor': doctor})

@login_required
def doctor_delete(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    doctor.delete()
    return redirect('/doctors/')