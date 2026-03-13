from django.db import models
import qrcode
from io import BytesIO
from django.core.files import File
from django.utils import timezone


class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    event_date = models.DateField()
    image = models.ImageField(upload_to='event_images/', blank=True, null=True)
    regular_price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    vip_price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    def registration_count(self):
        return self.registrations.count()

class Registration(models.Model):
    TICKET_CHOICES = [
        ('regular', 'Regular'),
        ('vip', 'VIP'),
    ]

    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='registrations', null=True, blank=True)
    event = models.ForeignKey(
        Event, 
        on_delete=models.CASCADE,
        related_name="registrations",
        )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    ticket_type = models.CharField(max_length=10, choices=TICKET_CHOICES, default='regular')

    payment_status = models.BooleanField(default=False)
    qr_code = models.ImageField(upload_to='qr_codes', blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def price(self):
        if self.ticket_type == 'vip':
            return self.event.vip_price
        return self.event.regular_price