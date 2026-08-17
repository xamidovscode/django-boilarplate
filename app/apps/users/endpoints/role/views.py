from django.db.models import Count, Q
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from apps.users import models
from . import serializers


@extend_schema_view(
    get=extend_schema(
        tags=["Роли"],
        summary="Список ролей",
        description=(
            "Возвращает список всех ролей с их правами (actions), цветом, "
            "а также количеством активных пользователей и прав в каждой роли."
        ),
    ),
    post=extend_schema(
        tags=["Роли"],
        summary="Создать роль",
        description="Создаёт новую роль с набором прав (actions), названием, описанием и цветом.",
    ),
)
class RoleListCreateAPIView(generics.ListCreateAPIView):
    queryset = (
        models.Role.objects.annotate(
            active_users_count=Count(
                "users",
                filter=Q(users__is_active=True, users__is_deleted=False),
                distinct=True,
            )
        ).order_by("-id")
    )
    pagination_class = None

    def get_serializer_class(self):
        if self.request.method == "POST":
            return serializers.RoleCreateSerializer
        return serializers.RoleListSerializer


@extend_schema_view(
    patch=extend_schema(
        tags=["Роли"],
        summary="Обновить роль",
        description="Частично обновляет название, описание, цвет или права (actions) роли.",
    ),
    delete=extend_schema(
        tags=["Роли"],
        summary="Удалить роль",
        description="Удаляет роль по id.",
    ),
)
class RoleRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Role.objects.all()
    http_method_names = ('patch', 'delete')

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return serializers.RoleUpdateSerializer
        return serializers.RoleDetailSerializer
