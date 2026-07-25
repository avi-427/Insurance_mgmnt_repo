from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Policy
from .serializers import PolicySerializer
from users.api_permissions import CustomerReadOnly


class PolicyListCreateView(generics.ListCreateAPIView):

    serializer_class = PolicySerializer
    permission_classes = [CustomerReadOnly]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return Policy.objects.all()

        return Policy.objects.filter(customer__user=user)


class PolicyDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = PolicySerializer
    permission_classes = [CustomerReadOnly]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return Policy.objects.all()

        return Policy.objects.filter(customer__user=user)