from rest_framework import serializers
from .models import Claim


class ClaimSerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source="customer.name",
        read_only=True
    )

    policy_number = serializers.CharField(
        source="policy.policy_number",
        read_only=True
    )

    class Meta:
        model = Claim
        fields = "__all__"