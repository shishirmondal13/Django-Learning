from django import forms

class PaymentForm(forms.Form):

    customer_name = forms.CharField(
        label="Customer Name",
        max_length=100
    )

    amount = forms.DecimalField(
        label="Payment Amount",
        max_digits=10,
        decimal_places=2
    )

    payment_method = forms.CharField(
        label="Payment Method",
        max_length=50
    )

    from django import forms

class PaymentForm(forms.Form):

    customer_name = forms.CharField(
        label="Customer Name",
        max_length=100,
        widget=forms.TextInput(attrs={
            'id': 'customerName',
            'class': 'form-control',
            'placeholder': 'Enter customer name'
        })
    )

    amount = forms.DecimalField(
        label="Payment Amount",
        widget=forms.NumberInput(attrs={
            'id': 'paymentAmount',
            'class': 'form-control',
            'placeholder': 'Enter amount'
        })
    )

    payment_method = forms.CharField(
        label="Payment Method",
        widget=forms.TextInput(attrs={
            'id': 'paymentMethod',
            'class': 'form-control',
            'placeholder': 'Enter payment method'
        })
    )