from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Patient, Doctor, Nurse, Appointment
from django.contrib.auth.models import User
from django import forms
from django.db.models import Q
from .forms import PatientForm, DoctorForm, NurseForm, AppointmentForm

@login_required
def patient_list(request):
    query = request.GET.get('q', '')
    patients = Patient.objects.all()
    if query:
        patients = patients.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(user__username__icontains=query) |
            Q(contact__icontains=query)
        )
    return render(request, 'hospital/patient_list.html', {'patients': patients, 'query': query})

@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'hospital/patient_detail.html', {'patient': patient})

@login_required
def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            patient = form.save(commit=False)
            patient.user = user
            patient.save()
            messages.success(request, 'Patient created successfully.')
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'hospital/patient_form.html', {'form': form})

@login_required
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient updated successfully.')
            return redirect('patient_detail', pk=pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'hospital/patient_form.html', {'form': form})

@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.user.delete()  # Delete user too
        patient.delete()
        messages.success(request, 'Patient deleted successfully.')
        return redirect('patient_list')

@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'hospital/doctor_list.html', {'doctors': doctors})

@login_required
def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    return render(request, 'hospital/doctor_detail.html', {'doctor': doctor})

@login_required
def doctor_create(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            doctor = form.save(commit=False)
            doctor.user = user
            doctor.save()
            messages.success(request, 'Doctor created successfully.')
            return redirect('doctor_list')
    else:
        form = DoctorForm()
    return render(request, 'hospital/doctor_form.html', {'form': form})

@login_required
def doctor_update(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor updated successfully.')
            return redirect('doctor_detail', pk=pk)
    else:
        form = DoctorForm(instance=doctor)
    return render(request, 'hospital/doctor_form.html', {'form': form})

@login_required
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.user.delete()
        doctor.delete()
        messages.success(request, 'Doctor deleted successfully.')
        return redirect('doctor_list')

@login_required
def nurse_list(request):
    nurses = Nurse.objects.all()
    return render(request, 'hospital/nurse_list.html', {'nurses': nurses})

@login_required
def nurse_detail(request, pk):
    nurse = get_object_or_404(Nurse, pk=pk)
    return render(request, 'hospital/nurse_detail.html', {'nurse': nurse})

@login_required
def nurse_create(request):
    if request.method == 'POST':
        form = NurseForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            nurse = form.save(commit=False)
            nurse.user = user
            nurse.save()
            messages.success(request, 'Nurse created successfully.')
            return redirect('nurse_list')
    else:
        form = NurseForm()
    return render(request, 'hospital/nurse_form.html', {'form': form})

@login_required
def nurse_update(request, pk):
    nurse = get_object_or_404(Nurse, pk=pk)
    if request.method == 'POST':
        form = NurseForm(request.POST, instance=nurse)
        if form.is_valid():
            form.save()
            messages.success(request, 'Nurse updated successfully.')
            return redirect('nurse_detail', pk=pk)
    else:
        form = NurseForm(instance=nurse)
    return render(request, 'hospital/nurse_form.html', {'form': form})

@login_required
def nurse_delete(request, pk):
    nurse = get_object_or_404(Nurse, pk=pk)
    if request.method == 'POST':
        nurse.user.delete()
        nurse.delete()
        messages.success(request, 'Nurse deleted successfully.')
        return redirect('nurse_list')
    return render(request, 'hospital/nurse_confirm_delete.html', {'nurse': nurse})

@login_required
def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'hospital/appointment_list.html', {'appointments': appointments})

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    return render(request, 'hospital/appointment_detail.html', {'appointment': appointment})

@login_required
def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            # Basic conflict check
            if Appointment.objects.filter(doctor=appointment.doctor, date=appointment.date, time=appointment.time).exists():
                messages.error(request, 'Appointment conflict: Doctor is not available at this time.')
                return render(request, 'hospital/appointment_form.html', {'form': form})
            appointment.save()
            messages.success(request, 'Appointment scheduled successfully.')
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'hospital/appointment_form.html', {'form': form})

@login_required
def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            updated = form.save(commit=False)
            if Appointment.objects.filter(doctor=updated.doctor, date=updated.date, time=updated.time).exclude(pk=pk).exists():
                messages.error(request, 'Appointment conflict: Doctor is not available at this time.')
                return render(request, 'hospital/appointment_form.html', {'form': form})
            updated.save()
            messages.success(request, 'Appointment updated successfully.')
            return redirect('appointment_detail', pk=pk)
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'hospital/appointment_form.html', {'form': form})

@login_required
def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Appointment deleted successfully.')
        return redirect('appointment_list')
    return render(request, 'hospital/appointment_confirm_delete.html', {'appointment': appointment})
