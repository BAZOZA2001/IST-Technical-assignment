from django.conf import settings
from django.db import models
from django.utils import timezone

User = settings.AUTH_USER_MODEL

class PurchaseRequest(models.Model):
    STATUS_CHOICES = [
        ('PENDING','Pending'),
        ('APPROVED','Approved'),
        ('REJECTED','Rejected'),
    ]
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_by = models.ForeignKey(User, related_name='requests', on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    proforma = models.FileField(upload_to='proformas/', null=True, blank=True)
    receipt = models.FileField(upload_to='receipts/', null=True, blank=True)
    purchase_order = models.FileField(upload_to='pos/', null=True, blank=True)
    last_approver = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='+')

class Approval(models.Model):
    request = models.ForeignKey(PurchaseRequest, related_name='approvals', on_delete=models.CASCADE)
    approver = models.ForeignKey(User, on_delete=models.CASCADE)
    level = models.PositiveSmallIntegerField()  # 1 or 2
    approved = models.BooleanField()
    comment = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

