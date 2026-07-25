from rest_framework.permissions import BasePermission


class IsAdministrator(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == "Administrator"
        )


class IsInsuranceAgent(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == "Insurance Agent"
        )


class IsCustomer(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == "Customer"
        )


class IsAdministratorOrAgent(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in [
                "Administrator",
                "Insurance Agent",
            ]
        )


# NEW
class IsAdministratorAgentOrCustomer(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in [
                "Administrator",
                "Insurance Agent",
                "Customer",
            ]
        )