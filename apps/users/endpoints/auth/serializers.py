from django.contrib.auth import authenticate
from rest_framework import serializers

from apps.users import models
from utils.exceptions import BadRequest


class LoginSerializer(serializers.Serializer):
    """POST /login/."""

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")

        if not username or not password:
            raise BadRequest({
                "msg": "Username va password majburiy"
            })

        user = authenticate(username=username, password=password)

        if not user:
            raise BadRequest({
                "msg": "Login yoki parol noto‘g‘ri"
            })

        if not user.is_active:
            raise BadRequest({
                "msg": "User aktiv emas"
            })

        attrs["user"] = user
        return attrs


class ProfileSerializer(serializers.ModelSerializer):
    """GET /profile/ — joriy user ma'lumotlari."""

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
        )


class ProfileUpdateSerializer(serializers.ModelSerializer):
    """PATCH /profile/ — joriy user profilini tahrirlash."""

    class Meta:
        model = models.User
        fields = (
            "id",
            "full_name",
            "phone",
        )
