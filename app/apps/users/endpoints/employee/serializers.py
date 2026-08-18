from rest_framework import serializers

from apps.users import models


class EmployeeSerializer(serializers.ModelSerializer):
    role_name = serializers.CharField(source="role.name", read_only=True)
    role_color = serializers.CharField(source="role.color", read_only=True)

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "role",
            "role_name",
            "role_color",
            "actions",
            "is_active",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class EmployeeCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    role = serializers.PrimaryKeyRelatedField(
        queryset=models.Role.objects.all(),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = models.User
        fields = (
            "username",
            "password",
            "full_name",
            "phone",
            "role",
            "actions",
            "is_active",
        )
        extra_kwargs = {
            "phone": {"required": False},
            "actions": {"required": False},
            "is_active": {"required": False},
        }


class EmployeeUpdateSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required=False, validators=[])
    password = serializers.CharField(write_only=True, min_length=6, required=False)
    role = serializers.PrimaryKeyRelatedField(
        queryset=models.Role.objects.all(),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = models.User
        fields = (
            "username",
            "password",
            "full_name",
            "phone",
            "role",
            "actions",
            "is_active",
        )
        extra_kwargs = {
            "full_name": {"required": False},
            "phone": {"required": False},
            "actions": {"required": False},
            "is_active": {"required": False},
        }
