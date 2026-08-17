from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from . import serializers


@extend_schema(
    tags=["Аутентификация"],
    summary="Вход в систему",
    description=(
        "Авторизует пользователя по логину и паролю и возвращает JWT-токены "
        "(access и refresh), а также данные пользователя и его права (actions)."
    ),
)
class LoginAPIView(APIView):
    serializer_class = serializers.LoginSerializer
    permission_classes = ()

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]
        tokens = user.get_tokens_for_user()

        return Response(
            {
                "user_id": user.id,
                "username": user.username,
                "full_name": user.full_name,
                "actions": user.actions,
                "access": tokens["access"],
                "refresh": tokens["refresh"],
            },
            status=status.HTTP_200_OK,
        )


@extend_schema_view(
    get=extend_schema(
        tags=["Аутентификация"],
        summary="Мой профиль",
        description="Возвращает данные текущего авторизованного пользователя (по токену).",
    ),
    patch=extend_schema(
        tags=["Аутентификация"],
        summary="Обновить мой профиль",
        description="Обновляет ФИО и телефон текущего авторизованного пользователя.",
    ),
)
class ProfileAPIView(generics.RetrieveUpdateAPIView):
    http_method_names = ("get", "patch")

    def get_object(self):
        return self.request.user

    def get_serializer_class(self):
        if self.request.method == "PATCH":
            return serializers.ProfileUpdateSerializer
        return serializers.ProfileSerializer
