from django.urls import path

from .views import (
    ActivePoliciesReport,
    ExpiredPoliciesReport,
    ClaimStatisticsReport,
    PremiumCollectionReport,
    CustomerGrowthReport,
    MonthlyBusinessReport,
)

urlpatterns = [

    path(
        "reports/active-policies/",
        ActivePoliciesReport.as_view()
    ),

    path(
        "reports/expired-policies/",
        ExpiredPoliciesReport.as_view()
    ),

    path(
        "reports/claim-statistics/",
        ClaimStatisticsReport.as_view()
    ),

    path(
        "reports/premium-collection/",
        PremiumCollectionReport.as_view()
    ),

    path(
        "reports/customer-growth/",
        CustomerGrowthReport.as_view()
    ),

    path(
        "reports/monthly-business/",
        MonthlyBusinessReport.as_view()
    ),

]