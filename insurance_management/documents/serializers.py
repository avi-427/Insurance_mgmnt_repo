from rest_framework import serializers
from .models import Document


class DocumentSerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source="customer.name",
        read_only=True
    )

    class Meta:
        model = Document
        fields = "__all__"