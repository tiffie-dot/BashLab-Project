from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.core.mail import EmailMessage
from django.contrib.auth.forms import UserCreationForm

from .models import Event, Registration
from .forms import RegistrationForm
from rest_framework import viewsets
from .serializers import EventSerializer, RegistrationSerializer

import qrcode
from io import BytesIO
from django.core.files.base import ContentFile



def home(request):
    query = request.GET.get('q', '')  # search query
    events = Event.objects.all()
    if query:
        events = events.filter(title__icontains=query)
    total_registrations = Registration.objects.count()
    return render(request, "home.html", {
        "events": events,
        "total_registrations": total_registrations,
        "query": query
    })


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    form = RegistrationForm()
    
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.event = event
            
            # Simulate payment: mark as paid if event is paid
            if event.is_paid:
                registration.payment_status = True
            
            registration.save()
            
            # Optional: send email here
            return redirect('event_detail', event_id=event.id)
    
    registrations = event.registrations.all()
    return render(request, 'event_detail.html', {
        'event': event,
        'form': form,
        'registrations': registrations
    })

def register(request, event_id):
    if not request.user.is_authenticated:
        return redirect(f"{reverse('login')}?next={request.path}")

    event = get_object_or_404(Event, id=event_id)
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.event = event
            registration.user = request.user  # Associate with user
            registration.save()
            if registration.price > 0:
                return redirect('payment', registration_id=registration.id)
            else:
                # For free events, mark as paid and generate QR
                registration.payment_status = True
                qr = qrcode.QRCode(box_size=10, border=4)
                qr.add_data(f"Registration ID: {registration.id}\nEvent: {event.title}\nTicket: {registration.get_ticket_type_display()}\nName: {registration.name}\nEmail: {registration.email}")
                qr.make(fit=True)
                img = qr.make_image(fill_color="black", back_color="white")
                buffer = BytesIO()
                img.save(buffer, format='PNG')
                file_name = f'qr_{registration.id}.png'
                registration.qr_code.save(file_name, ContentFile(buffer.getvalue()), save=True)
                registration.save()
                
                # Send email with QR code
                email = EmailMessage(
                    subject=f"Your Ticket for {event.title}",
                    body=f"Hi {registration.name},\n\nThanks for registering for {event.title}.\nYour ticket type: {registration.get_ticket_type_display()}\nAttached is your QR code for entry.",
                    to=[registration.email]
                )
                email.attach(file_name, buffer.getvalue(), 'image/png')
                email.send(fail_silently=True)
                
                return redirect('registration_success', registration_id=registration.id)
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form, 'event': event})

@login_required
def payment(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)

    # Ensure only the registrant (or staff) can access this payment page
    if request.user != registration.user and not request.user.is_staff:
        raise PermissionDenied()

    event = registration.event
    paid = registration.payment_status

    if request.method == 'POST' and not paid:
        # Mark as paid
        registration.payment_status = True

        # Generate QR code
        qr = qrcode.QRCode(box_size=10, border=4)
        qr.add_data(f"Registration ID: {registration.id}\nEvent: {event.title}\nTicket: {registration.get_ticket_type_display()}\nName: {registration.name}\nEmail: {registration.email}")
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        # Save QR code to model
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        file_name = f'qr_{registration.id}.png'
        registration.qr_code.save(file_name, ContentFile(buffer.getvalue()), save=True)
        registration.save()

        # Send email with QR code
        email = EmailMessage(
            subject=f"Your Ticket for {event.title}",
            body=f"Hi {registration.name},\n\nThanks for registering for {event.title}.\nYour ticket type: {registration.get_ticket_type_display()}\nAttached is your QR code for entry.",
            to=[registration.email]
        )
        email.attach(file_name, buffer.getvalue(), 'image/png')
        email.send(fail_silently=True)

        paid = True

    return render(request, 'payment.html', {'registration': registration, 'event': event, 'paid': paid})

@login_required
def registration_success(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)
    if request.user != registration.user and not request.user.is_staff:
        raise PermissionDenied()
    return render(request, "registration_success.html", {"registration": registration})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})
