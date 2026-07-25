from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticated

from users.permissions import IsAdministratorOrAgent

from .models import Customer
from .serializers import CustomerSerializer


class CustomerListCreateView(generics.ListCreateAPIView):

    queryset = Customer.objects.all().order_by("-id")

    serializer_class = CustomerSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdministratorOrAgent
    ]

    # Enable Search
    filter_backends = [
        filters.SearchFilter
    ]

    # Search Fields
    search_fields = [
        "name",
        "email",
        "phone",
        "address",
    ]


class CustomerDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Customer.objects.all()

    serializer_class = CustomerSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdministratorOrAgent
    ]