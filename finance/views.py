from django.shortcuts import render

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import BankAccount, Payment
from .forms import BankAccountForm, PaymentForm

# ---------------------------
# HOME - Página principal
# ---------------------------
@login_required
def home(request):
    # Muestra balance total y lista de cuentas
    accounts = BankAccount.objects.filter(user=request.user)
    total_balance = sum(a.balance for a in accounts)
    return render(request, 'finance/home.html', {'accounts': accounts, 'total_balance': total_balance})


# ---------------------------
# BANK ACCOUNT VIEWS
# ---------------------------

@login_required
def bankaccount_list(request):
    accounts = BankAccount.objects.filter(user=request.user)
    return render(request, 'finance/bankaccount_list.html', {'accounts': accounts})


@login_required
def bankaccount_create(request):
    if request.method == 'POST':
        form = BankAccountForm(request.POST)
        if form.is_valid():
            account = form.save(commit=False)
            account.user = request.user
            account.save()
            return redirect('bankaccount_list')
    else:
        form = BankAccountForm()
    return render(request, 'finance/bankaccount_form.html', {'form': form})


@login_required
def bankaccount_edit(request, pk):
    account = get_object_or_404(BankAccount, pk=pk, user=request.user)
    if request.method == 'POST':
        form = BankAccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()
            return redirect('bankaccount_list')
    else:
        form = BankAccountForm(instance=account)
    return render(request, 'finance/bankaccount_form.html', {'form': form})


@login_required
def bankaccount_delete(request, pk):
    account = get_object_or_404(BankAccount, pk=pk, user=request.user)
    if request.method == 'POST':
        account.delete()
        return redirect('bankaccount_list')
    return render(request, 'finance/bankaccount_confirm_delete.html', {'account': account})


# ---------------------------
# PAYMENT VIEWS
# ---------------------------

@login_required
def payment_list(request):
    payments = Payment.objects.filter(user=request.user).order_by('-date')
    return render(request, 'finance/payment_list.html', {'payments': payments})


@login_required
def payment_create(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.user = request.user
            payment.save()
            # Opcional: actualizar saldo de la cuenta
            payment.account.update_balance()
            return redirect('payment_list')
    else:
        form = PaymentForm()
    return render(request, 'finance/payment_form.html', {'form': form})


@login_required
def payment_edit(request, pk):
    payment = get_object_or_404(Payment, pk=pk, user=request.user)
    if request.method == 'POST':
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            form.save()
            payment.account.update_balance()
            return redirect('payment_list')
    else:
        form = PaymentForm(instance=payment)
    return render(request, 'finance/payment_form.html', {'form': form})


@login_required
def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk, user=request.user)
    if request.method == 'POST':
        payment.delete()
        payment.account.update_balance()
        return redirect('payment_list')
    return render(request, 'finance/payment_confirm_delete.html', {'payment': payment})
