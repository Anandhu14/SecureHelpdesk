from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .forms import TicketForm, TicketUpdateForm
from .models import Ticket

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created successfully.')
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'tickets/register.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'tickets/dashboard.html')

@login_required
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()

            messages.success(request, 'Your ticket has been created successfully.')
            return redirect('dashboard')

    else:
        form = TicketForm()

    return render(request, 'tickets/create_ticket.html', {'form': form})

@login_required
def my_tickets(request):
    tickets = Ticket.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'tickets/my_tickets.html',
        {'tickets': tickets}
    )

@login_required(login_url='login')
@user_passes_test(lambda user: user.is_staff, login_url='login')
def staff_dashboard(request):

    tickets = Ticket.objects.all().order_by('-created_at')

    if request.method == 'POST':
        ticket_id = request.POST.get('ticket_id')
        ticket = Ticket.objects.filter(id=ticket_id).first()

        if ticket:

            if request.POST.get('action') == 'delete':
                ticket.delete()
                messages.success(request, 'Ticket deleted successfully.')
                return redirect('staff_dashboard')

            form = TicketUpdateForm(request.POST, instance=ticket)

            if form.is_valid():
                form.save()
                messages.success(request, 'Ticket updated successfully.')
                return redirect('staff_dashboard')

            ticket.update_form = form

    for ticket_item in tickets:
        if not hasattr(ticket_item, 'update_form'):
            ticket_item.update_form = TicketUpdateForm(instance=ticket_item)

    return render(
        request,
        'tickets/staff_dashboard.html',
        {'tickets': tickets}
    )