from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from customers.models import Customer
from .models import Claim
from .serializers import ClaimSerializer
from users.api_permissions import CustomerClaimPermission


class ClaimListCreateView(generics.ListCreateAPIView):

    serializer_class = ClaimSerializer
    permission_classes = [CustomerClaimPermission]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return Claim.objects.all()

        customer = Customer.objects.get(user=user)

        return Claim.objects.filter(customer=customer)


class ClaimDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = ClaimSerializer
    permission_classes = [CustomerClaimPermission]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return Claim.objects.all()

        customer = Customer.objects.get(user=user)

        return Claim.objects.filter(customer=customer)