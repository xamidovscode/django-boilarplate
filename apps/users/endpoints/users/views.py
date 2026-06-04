from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from apps.users import models
from . import serializers


class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = models.User.objects.all().order_by("-id")
    permission_classes = (IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method == "POST":
            return serializers.UserCreateSerializer
        return serializers.UserListSerializer


class UserRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.User.objects.all()
    permission_classes = (IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return serializers.UserUpdateSerializer
        return serializers.UserDetailSerializer
