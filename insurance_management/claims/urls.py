from django.urls import path

from .views import (
    ClaimListCreateView,
    ClaimDetailView,
)

urlpatterns = [

    path(
        "claims/",
        ClaimListCreateView.as_view(),
        name="claim-list"
    ),

    path(
        "claims/<int:pk>/",
        ClaimDetailView.as_view(),
        name="claim-detail"
    ),

]