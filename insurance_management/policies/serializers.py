from rest_framework import serializers
from .models import Policy


class PolicySerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source="customer.name",
        read_only=True
    )

    class Meta:
        model = Policy
        fields = [
            "id",
            "customer",
            "customer_name",
            "policy_number",
            "policy_type",
            "premium_amount",
            "start_date",
            "end_date",
            "status",
        ]