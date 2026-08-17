from drf_spectacular.utils import extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Роли"],
    summary="Список ролей",
    description=(
        "Возвращает список всех ролей с их правами (actions), цветом, "
        "а также количеством активных пользователей и прав в каждой роли."
    ),
    responses=serializers.RoleListSerializer(many=True),
)
class RoleListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.RoleListService


@extend_schema(
    tags=["Роли"],
    summary="Создать роль",
    description="Создаёт новую роль с набором прав (actions), названием, описанием и цветом.",
    responses=serializers.RoleDetailSerializer,
)
class RoleCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.RoleCreateSerializer
    service_class = services.RoleCreateService


@extend_schema(
    tags=["Роли"],
    summary="Обновить роль",
    description="Частично обновляет название, описание, цвет или права (actions) роли.",
    responses=serializers.RoleDetailSerializer,
)
class RoleUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.RoleUpdateSerializer
    service_class = services.RoleUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Роли"],
    summary="Удалить роль",
    description=(
        "Удаляет роль по `pk`, ответ `{'success': true}`. Если роль закреплена "
        "за пользователями, возвращается ошибка 400."
    ),
)
class RoleDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.RoleDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
