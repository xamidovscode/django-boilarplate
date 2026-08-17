from django.contrib.auth import authenticate
from rest_framework import serializers

from apps.users import models
from utils.exceptions import BadRequest


class LoginSerializer(serializers.Serializer):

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


class LoginResponseSerializer(serializers.Serializer):
    """Faqat Swagger uchun: javob servisda dict ko'rinishida yig'iladi."""

    user_id = serializers.IntegerField()
    username = serializers.CharField()
    full_name = serializers.CharField()
    actions = serializers.ListField(child=serializers.CharField())
    access = serializers.CharField()
    refresh = serializers.CharField()


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "role",
            "actions",
        )


class ProfileUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.User
        fields = (
            "id",
            "full_name",
            "phone",
        )
        extra_kwargs = {
            "full_name": {"required": False},
            "phone": {"required": False},
        }
