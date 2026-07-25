from django.db import models
from customers.models import Customer
from policies.models import Policy


class PremiumPayment(models.Model):

    STATUS_CHOICES = (
        ("Paid", "Paid"),
        ("Pending", "Pending"),
        ("Failed", "Failed"),
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    policy = models.ForeignKey(
        Policy,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField()

    payment_mode = models.CharField(
        max_length=50
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Paid"
    )

    transaction_id = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.transaction_id