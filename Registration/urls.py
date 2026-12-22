from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import RegistrationViewSet

router = DefaultRouter()
router.register("", RegistrationViewSet, basename="registration")

urlpatterns = [
    path("", include(router.urls)),
    
]