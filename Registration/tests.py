from datetime import timedelta

from django.contrib.auth import get_user_model
from django.db import IntegrityError
from django.test import TestCase
from django.utils import timezone

from Events.models import Event
from .models import Registration


class RegistrationModelTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.organizer = User.objects.create_user(
            username="org", password="secret-password-123", is_organizer=True
        )
        self.participant = User.objects.create_user(
            username="participant", password="secret-password-123"
        )
        start = timezone.now() + timedelta(days=1)
        self.event = Event.objects.create(
            title="Atelier Python",
            description="Atelier pratique",
            location="En ligne",
            start_date=start,
            end_date=start + timedelta(hours=2),
            capacity=20,
            organizer=self.organizer,
        )

    def test_registration_default_status_and_str(self):
        reg = Registration.objects.create(user=self.participant, event=self.event)
        self.assertEqual(reg.status, Registration.Status.CONFIRMED)
        self.assertEqual(str(reg), "participant - Atelier Python (CONFIRMED)")

    def test_duplicate_registration_prevented(self):
        Registration.objects.create(user=self.participant, event=self.event)
        with self.assertRaises(IntegrityError):
            Registration.objects.create(user=self.participant, event=self.event)
