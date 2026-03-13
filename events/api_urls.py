from rest_framework.routers import DefaultRouter
from .views import EventViewSet, RegistrationViewSet


router = DefaultRouter()

router.register('events', EventViewSet)

router.register('registrations', RegistrationViewSet)

urlpatterns = router.urls