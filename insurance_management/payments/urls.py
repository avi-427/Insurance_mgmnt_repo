from django.urls import path
from .views import (
    PremiumPaymentListCreateView,
    PremiumPaymentDetailView
)

urlpatterns = [
    path(
        "payments/",
        PremiumPaymentListCreateView.as_view(),
        name="payment-list"
    ),

    path(
        "payments/<int:pk>/",
        PremiumPaymentDetailView.as_view(),
        name="payment-detail"
    ),
]