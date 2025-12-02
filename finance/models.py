from django.db import models
from django.contrib.auth.models import User

# MODELO: BankAccount (Cuenta Bancaria)
# Representa una cuenta bancaria que pertenece a un usuario.
# Un usuario puede tener múltiples cuentas.

class BankAccount(models.Model):
    # Relación con el usuario dueño de la cuenta.
    # CASCADE: si el usuario se elimina, también se eliminan sus cuentas.
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Nombre del banco 
    bank_name = models.CharField(max_length=100)

    # Número de cuenta.
    account_number = models.CharField(max_length=50)

    # Saldo actual de la cuenta.
    balance = models.DecimalField(max_digits=12, decimal_places=2)

    description = models.TextField(blank=True, null=True)

    # Cómo se mostrará esta cuenta cuando se imprima como texto (en el admin, listas, etc)
    def __str__(self):
        return f"{self.bank_name} - {self.account_number}"

    # Función opcional para recalcular el balance restando todos los pagos asociados
    # la usare para luego actualizar saldos automáticamente.
    def update_balance(self):
        """Actualiza el balance restando todos los pagos registrados en esta cuenta."""
        total_payments = self.payment_set.aggregate(total=models.Sum('amount'))['total'] or 0
        self.balance = self.balance - total_payments
        self.save()


# MODELO: Payment (movimientos en la cuenta)
# Representa un pago o gasto realizado desde una cuenta
# Especifica tipo, monto, fecha y tiene relación con una cuenta y un usuario.

class Payment(models.Model):
    # Tipos de pago disponibles
    PAYMENT_TYPES = [
        ('transfer', 'Transferencia'),
        ('mobile', 'Pago Móvil'),
        ('card', 'Tarjeta'),
        ('cash', 'Efectivo'),
        ('other', 'Otro'),
    ]

    # Usuario que hizo el pago (solo verá sus propios pagos)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Cuenta desde donde se realizó el pago
    account = models.ForeignKey(BankAccount, on_delete=models.CASCADE)

    # Tipo de pago (seleccionado desde PAYMENT_TYPES)
    type = models.CharField(max_length=20, choices=PAYMENT_TYPES)

    # Monto del pago
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    # Fecha en la que se realizó el pago
    date = models.DateField()

    # Descripción opcional (puede estar vacía)
    description = models.TextField(blank=True, null=True)

    # Representación en texto del pago
    def __str__(self):
        return f"{self.type} - {self.amount} ({self.date})"


# MODELO OPCIONAL: Transfer (Transferencia interna)
# Representa una transferencia entre DOS cuentas del mismo usuario.
# Pienso meter esta funcion despues de las otras

class Transfer(models.Model):
    # Usuario dueño de la transferencia
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Cuenta desde donde sale el dinero
    # related_name permite acceder a transferencias salientes
    from_account = models.ForeignKey(
        BankAccount,
        related_name='transfer_from',
        on_delete=models.CASCADE
    )

    # Cuenta donde entra el dinero
    # related_name permite acceder a transferencias entrantes
    to_account = models.ForeignKey(
        BankAccount,
        related_name='transfer_to',
        on_delete=models.CASCADE
    )

    # Monto transferido
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    # Fecha de la transferencia
    date = models.DateField()

    # Descripción opciona
    description = models.TextField(blank=True, null=True)

    # Cómo se muestra la transferencia en el admin u otros listados
    def __str__(self):
        return f"Transferencia de {self.from_account} → {self.to_account}"