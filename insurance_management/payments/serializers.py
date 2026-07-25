from rest_framework import serializers
from .models import PremiumPayment


class PaymentSerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source="customer.name",
        read_only=True
    )

    policy_number = serializers.CharField(
        source="policy.policy_number",
        read_only=True
    )

    class Meta:
        model = PremiumPayment
        fields = "__all__"