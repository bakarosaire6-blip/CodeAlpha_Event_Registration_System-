from django.db import transaction
from django.utils import timezone
from rest_framework import serializers
from Events.models import Event
from .models import Registration

class RegistrationSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    event_title = serializers.CharField(source="event.title", read_only=True)

    class Meta:
        model = Registration
        fields = ("id", "user", "event", "event_title", "status", "registered_at")
        read_only_fields = ("id", "user", "status", "registered_at")

    def create(self, validated_data):
        request = self.context["request"]
        user = request.user
        event_input = validated_data["event"]

        with transaction.atomic():
            event = Event.objects.select_for_update().get(pk=event_input.pk)

            if event.start_date <= timezone.now():
                raise serializers.ValidationError(
                    {"event": "impossible to register to an event already begin or done."}
                )
            existing = Registration.objects.filter(user=user, event=event).first()
            if existing and existing.status == Registration.Status.CONFIRMED:
                raise serializers.ValidationError(
                    {"event": "you are already registrated at this event"}
                )
            confirmed_count = event.registrations.filter(status=Registration.Status.CONFIRMED).count()
            if confirmed_count >= event.capacity:
                raise serializers.ValidationError(
                    {"event": "No place available"}
                )
            if existing:
                existing.status = Registration.Status.CONFIRMED
                existing.save(update_fields=["status"])
                return existing

            return Registration.objects.create(
                user=user,
                event=event,
                status=Registration.Status.CONFIRMED,
            )