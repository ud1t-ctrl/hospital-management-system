from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Bill
from appointments.models import Appointment
from django.utils import timezone

@login_required
def bill_list(request):
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    bills = Bill.objects.all().order_by('-created_on')
    if query:
        bills = bills.filter(appointment__patient__first_name__icontains=query) | bills.filter(appointment__patient__last_name__icontains=query)
    if status_filter:
        bills = bills.filter(status=status_filter)
    return render(request, 'billing/bill_list.html', {
        'bills': bills,
        'query': query,
        'status_filter': status_filter,
    })

@login_required
def bill_create(request):
    appointments = Appointment.objects.all()
    if request.method == 'POST':
        Bill.objects.create(
            appointment_id=request.POST['appointment'],
            amount=request.POST['amount'],
            description=request.POST['description'],
        )
        return redirect('/billing/')
    return render(request, 'billing/bill_create.html', {'appointments': appointments})

@login_required
def bill_pay(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    bill.status = 'Paid'
    bill.paid_on = timezone.now()
    bill.save()
    return redirect('/billing/')

@login_required
def bill_print(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    return render(request, 'billing/bill_print.html', {'bill': bill})