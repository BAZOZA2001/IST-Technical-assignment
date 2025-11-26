from django.urls import path
from .views import (
    RequestListCreateView, ApproveRequestView, RejectRequestView
)

urlpatterns = [
    path('requests/', RequestListCreateView.as_view(), name="requests"),
    path('requests/<int:pk>/approve/', ApproveRequestView.as_view(), name="approve"),
    path('requests/<int:pk>/reject/', RejectRequestView.as_view(), name="reject"),
]
