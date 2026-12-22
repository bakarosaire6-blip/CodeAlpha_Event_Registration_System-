from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    is_organizer = models.BooleanField(default=False, verbose_name="is organizer")

    def __str__(self):
        return self.username



