from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from apps.users import models
from . import serializers


@extend_schema_view(
    get=extend_schema(
        tags=["Пользователи"],
        summary="Список пользователей",
        description=(
            "Возвращает постраничный список всех пользователей системы "
            "(id, логин, ФИО, телефон, роль, статус активности)."
        ),
    ),
    post=extend_schema(
        tags=["Пользователи"],
        summary="Создать пользователя",
        description=(
            "Создаёт нового пользователя. Если указана роль, права (actions) этой роли "
            "автоматически добавляются пользователю."
        ),
    ),
)
class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = models.User.objects.all().order_by("-id")


    def get_serializer_class(self):
        if self.request.method == "POST":
            return serializers.UserCreateSerializer
        return serializers.UserListSerializer


@extend_schema_view(
    get=extend_schema(
        tags=["Пользователи"],
        summary="Данные пользователя",
        description="Возвращает подробную информацию об одном пользователе по его id.",
    ),
    put=extend_schema(
        tags=["Пользователи"],
        summary="Обновить пользователя (полностью)",
        description="Полностью обновляет данные пользователя. Все поля обязательны.",
    ),
    patch=extend_schema(
        tags=["Пользователи"],
        summary="Обновить пользователя (частично)",
        description=(
            "Частично обновляет данные пользователя. Если меняется роль, "
            "права (actions) новой роли добавляются пользователю автоматически."
        ),
    ),
    delete=extend_schema(
        tags=["Пользователи"],
        summary="Удалить пользователя",
        description="Удаляет пользователя по id.",
    ),
)
class UserRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.User.objects.all()


    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return serializers.UserUpdateSerializer
        return serializers.UserDetailSerializer
