from django.urls import path
from .views import PolicyListCreateView, PolicyDetailView

urlpatterns = [
    path("policies/", PolicyListCreateView.as_view(), name="policy-list"),
    path("policies/<int:pk>/", PolicyDetailView.as_view(), name="policy-detail"),
]