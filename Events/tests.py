from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from .models import Event


class EventModelTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.organizer = User.objects.create_user(
            username="organizer1", password="secret-password-123", is_organizer=True
        )

    def test_event_creation_and_str(self):
        start = timezone.now() + timedelta(days=1)
        end = start + timedelta(hours=3)
        event = Event.objects.create(
            title="Conférence Django",
            description="Introduction à Django 5",
            location="Paris",
            start_date=start,
            end_date=end,
            capacity=50,
            organizer=self.organizer,
        )
        event.full_clean()
        self.assertEqual(str(event), "Conférence Django")

    def test_end_date_must_be_after_start_date(self):
        start = timezone.now() + timedelta(days=1)
        event = Event(
            title="Invalid Event",
            description="Dates invalides",
            location="Lyon",
            start_date=start,
            end_date=start - timedelta(hours=1),
            capacity=10,
            organizer=self.organizer,
        )
        with self.assertRaises(ValidationError):
            event.full_clean()
