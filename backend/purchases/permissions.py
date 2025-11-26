from rest_framework.permissions import BasePermission

class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name="Staff").exists()

class IsApprover(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name__icontains="Approver").exists()

class IsFinance(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name="Finance").exists()
