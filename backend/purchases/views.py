from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import PurchaseRequest
from .serializers import PurchaseRequestSerializer
from .permissions import IsStaff, IsApprover, IsFinance

class RequestListCreateView(generics.ListCreateAPIView):
    serializer_class = PurchaseRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Staff").exists():
            return PurchaseRequest.objects.filter(created_by=user)
        return PurchaseRequest.objects.all()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class ApproveRequestView(generics.UpdateAPIView):
    serializer_class = PurchaseRequestSerializer
    queryset = PurchaseRequest.objects.all()
    permission_classes = [IsAuthenticated, IsApprover]

    def update(self, request, *args, **kwargs):
        req = self.get_object()
        if req.status != "PENDING":
            return Response({"error": "Request already processed!"}, status=400)

        req.status = "APPROVED"
        req.approved_by = request.user
        req.save()
        return Response({"message": "Request Approved!"})


class RejectRequestView(generics.UpdateAPIView):
    serializer_class = PurchaseRequestSerializer
    queryset = PurchaseRequest.objects.all()
    permission_classes = [IsAuthenticated, IsApprover]

    def update(self, request, *args, **kwargs):
        req = self.get_object()
        if req.status != "PENDING":
            return Response({"error": "Request already processed!"}, status=400)

        req.status = "REJECTED"
        req.approved_by = request.user
        req.save()
        return Response({"message": "Request Rejected!"})

