from drf_spectacular.utils import extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Аутентификация"],
    summary="Вход в систему",
    description=(
        "Авторизует пользователя по логину и паролю и возвращает JWT-токены "
        "(access и refresh), а также данные пользователя и его права (actions)."
    ),
    responses=serializers.LoginResponseSerializer,
)
class LoginAPIView(ServiceView):
    http_method_names = ["post"]
    permission_classes = ()
    serializer_class = serializers.LoginSerializer
    service_class = services.LoginService


@extend_schema(
    tags=["Аутентификация"],
    summary="Мой профиль",
    description="Возвращает данные текущего авторизованного пользователя (по токену).",
    responses=serializers.ProfileSerializer,
)
class ProfileAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.ProfileService


@extend_schema(
    tags=["Аутентификация"],
    summary="Обновить мой профиль",
    description=(
        "Частично обновляет ФИО и телефон текущего авторизованного пользователя. "
        "В ответе возвращается полный профиль."
    ),
    responses=serializers.ProfileSerializer,
)
class ProfileUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.ProfileUpdateSerializer
    service_class = services.ProfileUpdateService
