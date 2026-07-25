from django.core.management.base import BaseCommand
from faker import Faker
import random

from users.models import User
from customers.models import Customer

fake = Faker()


class Command(BaseCommand):

    help = "Generate fake customers"

    def handle(self, *args, **kwargs):

        for i in range(50):

            email = f"customer{i+1}@gmail.com"

            if User.objects.filter(email=email).exists():
                continue

            user = User.objects.create_user(
                email=email,
                name=fake.name(),
                password="customer123",
                role="Customer"
            )

            Customer.objects.create(
                user=user,
                name=user.name,
                email=email,
                phone=fake.phone_number()[:15],
                address=fake.address(),
                dob=fake.date_of_birth(
                    minimum_age=18,
                    maximum_age=70
                )
            )

        self.stdout.write(
            self.style.SUCCESS("50 Customers Created Successfully")
        )

        from policies.models import Policy

        customers = Customer.objects.all()

        policy_types = [
            "Health",
            "Life",
            "Vehicle",
            "Travel",
        ]

        statuses = [
            "Active",
            "Expired",
            "Pending",
        ]

        for customer in customers:
            Policy.objects.create(

                customer=customer,

                policy_number=f"POL{random.randint(10000, 99999)}",

                policy_type=random.choice(policy_types),

                premium_amount=random.randint(5000, 50000),

                coverage_amount=random.randint(100000, 1000000),

                start_date=fake.date_between("-2y", "today"),

                end_date=fake.date_between("today", "+3y"),

                status=random.choice(statuses)

            )
        print("policy added","*"*50)

        from claims.models import Claim

        for policy in Policy.objects.all():

            if random.choice([True, False]):
                Claim.objects.create(

                    customer=policy.customer,

                    policy=policy,

                    claim_number=f"CLM{random.randint(1000, 9999)}",

                    claim_amount=random.randint(1000, 100000),

                    status=random.choice([
                        "Pending",
                        "Approved",
                        "Rejected"
                    ])
                )

        from payments.models import PremiumPayment

        for policy in Policy.objects.all():
            PremiumPayment.objects.create(

                customer=policy.customer,

                policy=policy,

                amount=policy.premium_amount,

                payment_date=fake.date_this_year(),

                status=random.choice([
                    "Paid",
                    "Pending",
                    "Failed"
                ])
            )