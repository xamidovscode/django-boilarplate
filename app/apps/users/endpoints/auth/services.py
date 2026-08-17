from typing import Any

from utils.service_view import BaseService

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
