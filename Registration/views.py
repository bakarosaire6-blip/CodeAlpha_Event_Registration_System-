from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Registration
from .serializers import RegistrationSerializer

class RegistrationViewSet(viewsets.ModelViewSet):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["get", "post", "delete", "head", "options"]

    def get_queryset(self):
        return(
            Registration.objects.filter(user=self.request.user).select_related('event', 'user').order_by('-registered_at')
        )
    
    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        registration = self.get_object()
        if registration.status == Registration.Status.CANCELLED:
            return Response(
                {"detail": "This registration has already been cancelled"},
                status = status.HTTP_400_BAD_REQUEST,
            )
        registration.status = Registration.Status.CANCELLED
        registration.save(update_fields=["status"])
        serializer = self.get_serializer(registration)
        return Response(serializer.data, status=status.HTTP_200_OK)
        
