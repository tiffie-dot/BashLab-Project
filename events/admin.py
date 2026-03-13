from django.contrib import admin
from .models import Event, Registration, Category


class RegistrationInline(admin.TabularInline):

    model = Registration

    extra = 0


class EventAdmin(admin.ModelAdmin):

    list_display = ("title", "location", "event_date")

    inlines = [RegistrationInline]


admin.site.register(Event, EventAdmin)
admin.site.register(Registration)
admin.site.register(Category)