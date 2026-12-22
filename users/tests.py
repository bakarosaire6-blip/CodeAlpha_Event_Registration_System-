from django.contrib.auth import get_user_model
from django.test import TestCase


class CustomUserModelTests(TestCase):
    def test_create_user_defaults_and_str(self):
        User = get_user_model()
        user = User.objects.create_user(username="alice", password="secret-password-123")
        self.assertFalse(user.is_organizer)
        self.assertEqual(str(user), "alice")
