from rest_framework.permissions import BasePermission, SAFE_METHODS


class CustomerReadOnly(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        if request.user.role in ["Administrator", "Insurance Agent"]:
            return True

        # Customer
        return request.method in SAFE_METHODS



from rest_framework.permissions import BasePermission, SAFE_METHODS


class CustomerClaimPermission(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        if request.user.role in ["Administrator", "Insurance Agent"]:
            return True

        # Customer can only view and create claims
        return request.method in SAFE_METHODS or request.method == "POST"