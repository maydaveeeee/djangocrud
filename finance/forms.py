from django import forms
from .models import BankAccount, Payment

class BankAccountForm(forms.ModelForm):
    class Meta:
        model = BankAccount
        fields = ['bank_name', 'account_number', 'balance', 'description']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['type', 'amount', 'date', 'description', 'account']
