from rest_framework import serializers

from apps.users import models


class UserListSerializer(serializers.ModelSerializer):
    """GET /users/ — ro'yxat."""

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "role",
            "is_active",
        )


class UserCreateSerializer(serializers.ModelSerializer):
    """POST /users/ — yangi user yaratish."""

    password = serializers.CharField(write_only=True)

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "password",
            "full_name",
            "phone",
            "role",
            "actions",
        )

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = models.User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserDetailSerializer(serializers.ModelSerializer):
    """GET /users/{id}/ — bitta user."""

    all_actions = serializers.ReadOnlyField()

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "role",
            "actions",
            "all_actions",
            "is_active",
        )


class UserUpdateSerializer(serializers.ModelSerializer):
    """PATCH/PUT /users/{id}/ — userni tahrirlash."""

    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "password",
            "full_name",
            "phone",
            "role",
            "actions",
            "is_active",
        )

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)
        user = super().update(instance, validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user
