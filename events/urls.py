from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path("", views.home, name="home"),

    path("event/<int:event_id>/", views.event_detail, name="event_detail"),

    path('payment/<int:registration_id>/', views.payment, name='payment'),

    path('register/<int:event_id>/', views.register, name='register'),
    
    path('registration-success/<int:registration_id>/', views.registration_success, name='registration_success'),

    path('accounts/', include('django.contrib.auth.urls')),

    path('signup/', views.signup, name='signup'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)