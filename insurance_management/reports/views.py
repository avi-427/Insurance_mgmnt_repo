from django.db.models import Sum
from django.db.models.functions import TruncMonth

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from customers.models import Customer
from customers.serializers import CustomerSerializer

from policies.models import Policy
from policies.serializers import PolicySerializer

from claims.models import Claim
from claims.serializers import ClaimSerializer

from payments.models import PremiumPayment
from payments.serializers import PaymentSerializer

from documents.models import Document

from users.permissions import (
    IsAdministrator,
    IsAdministratorOrAgent,
)


# =====================================================
# Active Policies Report
# =====================================================

class ActivePoliciesReport(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdministrator
    ]

    def get(self, request):

        return Response({
            "active_policies":
            Policy.objects.filter(
                status="Active"
            ).count()
        })


# =====================================================
# Expired Policies Report
# =====================================================

class ExpiredPoliciesReport(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdministrator
    ]

    def get(self, request):

        return Response({
            "expired_policies":
            Policy.objects.filter(
                status="Expired"
            ).count()
        })


# =====================================================
# Claim Statistics
# =====================================================

class ClaimStatisticsReport(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdministrator
    ]

    def get(self, request):

        return Response({

            "Pending":
            Claim.objects.filter(
                status="Pending"
            ).count(),

            "Approved":
            Claim.objects.filter(
                status="Approved"
            ).count(),

            "Rejected":
            Claim.objects.filter(
                status="Rejected"
            ).count(),

        })


# =====================================================
# Premium Collection
# =====================================================

class PremiumCollectionReport(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdministrator
    ]

    def get(self, request):

        return Response({

            "total":

            PremiumPayment.objects.aggregate(

                total=Sum("amount")

            )["total"] or 0

        })


# =====================================================
# Customer Growth
# =====================================================

class CustomerGrowthReport(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdministrator
    ]

    def get(self, request):

        return Response({

            "total_customers":

            Customer.objects.count()

        })


# =====================================================
# Dashboard Report
# =====================================================

class MonthlyBusinessReport(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        role = request.user.role

        # =====================================================
        # CUSTOMER DASHBOARD
        # =====================================================

        if role == "Customer":

            customer = request.user.customer

            payments = PremiumPayment.objects.filter(
                customer=customer
            )

            claims = Claim.objects.filter(
                customer=customer
            )

            policies = Policy.objects.filter(
                customer=customer
            )

            documents = Document.objects.filter(
                customer=customer
            )

            return Response({

                "customers": 1,

                "policies": policies.count(),

                "payments": payments.count(),

                "claims": claims.count(),

                "documents": documents.count(),

                "premium_collection":

                    payments.aggregate(
                        total=Sum("amount")
                    )["total"] or 0,

                "policy_status": {

                    "Active":

                    policies.filter(
                        status="Active"
                    ).count(),

                    "Expired":

                    policies.filter(
                        status="Expired"
                    ).count(),

                    "Cancelled":

                    policies.filter(
                        status="Cancelled"
                    ).count(),

                },

                "claim_status": {

                    "Pending":

                    claims.filter(
                        status="Pending"
                    ).count(),

                    "Approved":

                    claims.filter(
                        status="Approved"
                    ).count(),

                    "Rejected":

                    claims.filter(
                        status="Rejected"
                    ).count(),

                },

                "recent_customers": [],

                "recent_payments":

                PaymentSerializer(

                    payments.order_by("-payment_date")[:5],

                    many=True

                ).data,

                "recent_claims":

                ClaimSerializer(

                    claims.order_by("-claim_date")[:5],

                    many=True

                ).data,

                "my_policies":

                PolicySerializer(

                    policies,

                    many=True

                ).data,

                "monthly_premium": [

                    {

                        "month": item["month"].strftime("%b"),

                        "amount": item["total"]

                    }

                    for item in

                    payments

                    .annotate(
                        month=TruncMonth("payment_date")
                    )

                    .values("month")

                    .annotate(
                        total=Sum("amount")
                    )

                    .order_by("month")

                ]

            })

        # =====================================================
        # ADMIN & INSURANCE AGENT DASHBOARD
        # =====================================================

        recent_customers = Customer.objects.order_by(
            "-id"
        )[:5]

        premium_total = PremiumPayment.objects.aggregate(
            total=Sum("amount")
        )["total"] or 0

        monthly_premium = (

            PremiumPayment.objects

            .annotate(
                month=TruncMonth("payment_date")
            )

            .values("month")

            .annotate(
                total=Sum("amount")
            )

            .order_by("month")

        )

        return Response({

            "customers":

            Customer.objects.count(),

            "policies":

            Policy.objects.count(),

            "claims":

            Claim.objects.count(),

            "documents":

            Document.objects.count(),

            "premium_collection":

            premium_total,

            "policy_status": {

                "Active":

                Policy.objects.filter(
                    status="Active"
                ).count(),

                "Expired":

                Policy.objects.filter(
                    status="Expired"
                ).count(),

                "Cancelled":

                Policy.objects.filter(
                    status="Cancelled"
                ).count(),

            },

            "claim_status": {

                "Pending":

                Claim.objects.filter(
                    status="Pending"
                ).count(),

                "Approved":

                Claim.objects.filter(
                    status="Approved"
                ).count(),

                "Rejected":

                Claim.objects.filter(
                    status="Rejected"
                ).count(),

            },

            "monthly_premium": [

                {

                    "month": item["month"].strftime("%b"),

                    "amount": item["total"]

                }

                for item in monthly_premium

            ],

            "recent_customers":

            CustomerSerializer(

                recent_customers,

                many=True

            ).data

        })