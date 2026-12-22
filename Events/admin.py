from django.contrib import admin

from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "start_date", "end_date", "capacity", "organizer")
    list_filter = ("start_date", "location")
    search_fields = ("title", "description", "location", "organizer__username")
