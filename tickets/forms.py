from django import forms
from .models import Ticket


class TicketForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = ['title', 'description', 'priority']

class TicketUpdateForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = ['assigned_to', 'status']
