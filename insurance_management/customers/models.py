from django.db import models
from users.models import User


class Customer(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="customer"
    )

    name = models.CharField(max_length=100)

    dob = models.DateField()

    phone = models.CharField(max_length=15)

    address = models.TextField()

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name