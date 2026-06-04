from rest_framework import serializers

from apps.users import models


class RoleListSerializer(serializers.ModelSerializer):
    """GET /roles/ — ro'yxat."""

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
        )


class RoleCreateSerializer(serializers.ModelSerializer):
    """POST /roles/ — yangi rol yaratish."""

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "actions",
        )


class RoleDetailSerializer(serializers.ModelSerializer):
    """GET /roles/{id}/ — bitta rol."""

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "actions",
        )


class RoleUpdateSerializer(serializers.ModelSerializer):
    """PATCH/PUT /roles/{id}/ — rolni tahrirlash."""

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "actions",
        )
