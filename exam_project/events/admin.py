from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'location', 'event_date', 'max_guests', 'created_at')
    list_filter = ('location',)
    search_fields = ('title', 'location')
