from django.db.models import Count, Q
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from apps.users import models
from . import serializers


@extend_schema(tags=["Roles"])
class RoleListCreateAPIView(generics.ListCreateAPIView):
    queryset = (
        models.Role.objects.annotate(
            active_users_count=Count(
                "users",
                filter=Q(users__is_active=True, users__is_deleted=False),
                distinct=True,
            )
        ).order_by("-id")
    )
    permission_classes = (IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method == "POST":
            return serializers.RoleCreateSerializer
        return serializers.RoleListSerializer


@extend_schema(tags=["Roles"])
class RoleRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Role.objects.all()
    permission_classes = (IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return serializers.RoleUpdateSerializer
        return serializers.RoleDetailSerializer
