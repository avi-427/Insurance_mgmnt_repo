from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Document
from .serializers import DocumentSerializer
from users.api_permissions import CustomerReadOnly

class DocumentListCreateView(generics.ListCreateAPIView):

    serializer_class = DocumentSerializer
    permission_classes = [CustomerReadOnly]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return Document.objects.all()

        return Document.objects.filter(customer__user=user)


class DocumentDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = DocumentSerializer
    permission_classes = [CustomerReadOnly]

    def get_queryset(self):

        user = self.request.user

        if user.role in ["Administrator", "Insurance Agent"]:
            return Document.objects.all()

        return Document.objects.filter(customer__user=user)