from django.db import models
from customers.models import Customer
from policies.models import Policy


class Claim(models.Model):

    STATUS_CHOICES = (
        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="claims"
    )

    policy = models.ForeignKey(
        Policy,
        on_delete=models.CASCADE,
        related_name="claims"
    )

    claim_number = models.CharField(
        max_length=100,
        unique=True
    )

    claim_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    claim_date = models.DateField()

    reason = models.TextField()

    remarks = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    def __str__(self):
        return self.claim_number