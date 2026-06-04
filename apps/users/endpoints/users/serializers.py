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
        role = validated_data.get("role")
        actions = validated_data.get("actions") or []

        # Tanlangan role'ning action'larini user'ga avtomatik biriktiramiz.
        if role:
            actions = list(dict.fromkeys([*role.actions, *actions]))
        validated_data["actions"] = actions

        user = models.User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserDetailSerializer(serializers.ModelSerializer):
    """GET /users/{id}/ — bitta user."""

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "role",
            "actions",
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
        old_role_id = instance.role_id
        new_role = validated_data.get("role", instance.role)

        user = super().update(instance, validated_data)

        # Role o'zgargan bo'lsa, yangi role action'larini user'ga qayta biriktiramiz.
        if new_role and new_role.id != old_role_id:
            user.actions = list(dict.fromkeys([*new_role.actions, *user.actions]))
            user.save(update_fields=["actions"])

        if password:
            user.set_password(password)
            user.save()
        return user
