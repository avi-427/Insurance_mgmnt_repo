from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import PremiumPayment
from .serializers import PaymentSerializer

from users.api_permissions import CustomerReadOnly

class PremiumPaymentListCreateView(generics.ListCreateAPIView):

    serializer_class = PaymentSerializer
    permission_classes = [CustomerReadOnly]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return PremiumPayment.objects.all()

        return PremiumPayment.objects.filter(customer__user=user)


class PremiumPaymentDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = PaymentSerializer
    permission_classes = [CustomerReadOnly]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return PremiumPayment.objects.all()

        return PremiumPayment.objects.filter(customer__user=user)