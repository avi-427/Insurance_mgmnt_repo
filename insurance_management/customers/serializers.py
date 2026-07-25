from rest_framework import serializers
from .models import Customer
from users.models import User


class CustomerSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=False
    )

    class Meta:
        model = Customer
        fields = [
            "id",
            "user",
            "name",
            "email",
            "phone",
            "address",
            "dob",
            "password",
        ]
        read_only_fields = ["user"]

    def create(self, validated_data):

        password = validated_data.pop("password")

        email = validated_data["email"]
        name = validated_data["name"]

        user = User.objects.create_user(
            email=email,
            name=name,
            password=password,
            role="Customer",
        )

        customer = Customer.objects.create(
            user=user,
            **validated_data
        )

        return customer

    def update(self, instance, validated_data):

        validated_data.pop("password", None)

        instance.name = validated_data.get("name", instance.name)
        instance.email = validated_data.get("email", instance.email)
        instance.phone = validated_data.get("phone", instance.phone)
        instance.address = validated_data.get("address", instance.address)
        instance.dob = validated_data.get("dob", instance.dob)

        instance.save()

        instance.user.name = instance.name
        instance.user.email = instance.email
        instance.user.save()

        return instance