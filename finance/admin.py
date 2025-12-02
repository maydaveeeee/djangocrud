from django.contrib import admin
from .models import BankAccount, Payment, Transfer

# ---------------------------
# Admin para BankAccount
# ---------------------------
@admin.register(BankAccount)
class BankAccountAdmin(admin.ModelAdmin):
    list_display = ('bank_name', 'account_number', 'balance', 'user')
    search_fields = ('bank_name', 'account_number')
    list_filter = ('bank_name', 'user')


# ---------------------------
# Admin para Payment
# ---------------------------
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('type', 'amount', 'date', 'account', 'user')
    search_fields = ('type', 'description')
    list_filter = ('type', 'date', 'account', 'user')


# ---------------------------
# Admin para Transfer (Opcional)
# ---------------------------
@admin.register(Transfer)
class TransferAdmin(admin.ModelAdmin):
    list_display = ('from_account', 'to_account', 'amount', 'date', 'user')
    search_fields = ('description',)
    list_filter = ('date', 'user')
