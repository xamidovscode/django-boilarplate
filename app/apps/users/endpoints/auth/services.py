from typing import Any

from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.settings import api_settings
from rest_framework_simplejwt.tokens import RefreshToken

from utils.service_view import BaseService

from apps.users import models
from . import serializers


class LoginService(BaseService):
    """Login: serializer autentifikatsiyani tekshiradi, servis token qaytaradi."""

    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        user = serializer.validated_data["user"]
        tokens = user.get_tokens_for_user()
        self.logger.info("Tizimga kirildi: user=%s", user)
        return {
            "user_id": user.id,
            "username": user.username,
            "full_name": user.full_name,
            "actions": user.actions,
            "access": tokens["access"],
            "refresh": tokens["refresh"],
        }


class TokenRefreshService(BaseService):
    """Refresh token evaziga yangi access token beradi."""

    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        refresh = self.get_token(serializer.validated_data["refresh"])
        self.check_user(refresh)
        return {"access": str(refresh.access_token)}

    def get_token(self, raw: str) -> RefreshToken:
        try:
            return RefreshToken(raw)
        except TokenError:
            raise self.error("Refresh token yaroqsiz yoki muddati tugagan.")

    def check_user(self, refresh: RefreshToken) -> None:
        """Bloklangan yoki o'chirilgan xodimga yangi token bermaymiz."""
        user_id = refresh.payload.get(api_settings.USER_ID_CLAIM)
        user = models.User.objects.filter(pk=user_id).first()
        if user is None or user.is_deleted or not user.is_active:
            raise self.error("Foydalanuvchi faol emas.")


class ProfileService(BaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.ProfileSerializer(self.user).data


class ProfileUpdateService(BaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        user = self.user
        data = serializer.validated_data
        for field, value in data.items():
            setattr(user, field, value)
        if data:
            user.save(update_fields=[*data.keys(), "updated_at"])
        self.logger.info("Profil yangilandi: user=%s", user)
        return serializers.ProfileSerializer(user).data
