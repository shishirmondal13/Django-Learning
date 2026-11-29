from django.shortcuts import render
from .forms import PaymentForm

def payment_form(request):
    form = PaymentForm()

    return render(request, 'payments/form.html', {
        'form': form
    })