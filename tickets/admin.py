from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'created_by',
        'assigned_to',
        'priority',
        'status',
        'created_at',
    )

    list_filter = ('priority', 'status', 'created_at')

    search_fields = ('title', 'description')

    readonly_fields = ('created_at', 'updated_at')