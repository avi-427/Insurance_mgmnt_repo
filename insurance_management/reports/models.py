from django.db.models import Sum, Count
from rest_framework.response import Response
from rest_framework.views import APIView

from customers.models import Customer
from policies.models import Policy
from claims.models import Claim
from payments.models import PremiumPayment


class ActivePoliciesReport(APIView):

    def get(self, request):
        total = Policy.objects.filter(status="Active").count()

        return Response({
            "active_policies": total
        })


class ExpiredPoliciesReport(APIView):

    def get(self, request):
        total = Policy.objects.filter(status="Expired").count()

        return Response({
            "expired_policies": total
        })


class ClaimStatisticsReport(APIView):

    def get(self, request):

        pending = Claim.objects.filter(status="Pending").count()

        approved = Claim.objects.filter(status="Approved").count()

        rejected = Claim.objects.filter(status="Rejected").count()

        return Response({
            "pending": pending,
            "approved": approved,
            "rejected": rejected
        })


class PremiumCollectionReport(APIView):

    def get(self, request):

        total = PremiumPayment.objects.aggregate(
            total=Sum("amount")
        )

        return Response(total)


class CustomerGrowthReport(APIView):

    def get(self, request):

        total = Customer.objects.count()

        return Response({
            "total_customers": total
        })


class MonthlyBusinessReport(APIView):

    def get(self, request):

        return Response({

            "customers": Customer.objects.count(),

            "policies": Policy.objects.count(),

            "claims": Claim.objects.count(),

            "premium_collection":
                PremiumPayment.objects.aggregate(
                    total=Sum("amount")
                )["total"] or 0

        })