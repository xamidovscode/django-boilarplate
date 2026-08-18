from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Сотрудники"],
    summary="Список сотрудников",
    description=(
        "Возвращает список сотрудников. По умолчанию возвращаются **все** "
        "сотрудники, включая удалённых — фильтрацией управляет фронтенд через "
        "`is_deleted`. Поддерживает фильтры по роли и активности, а также "
        "поиск по ФИО (`search`)."
    ),
    parameters=[
        OpenApiParameter(
            "is_deleted",
            bool,
            description="`false` — только неудалённые, `true` — только удалённые. Без параметра возвращаются все.",
        ),
        OpenApiParameter("role", int, description="ID роли"),
        OpenApiParameter("is_active", bool, description="Активен ли сотрудник"),
        OpenApiParameter("search", str, description="Поиск по ФИО сотрудника"),
    ],
    responses=serializers.EmployeeSerializer(many=True),
)
class EmployeeListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.EmployeeListService


@extend_schema(
    tags=["Сотрудники"],
    summary="Детали сотрудника",
    description="Возвращает сотрудника по `pk` вместе с ролью и правами (actions).",
    responses=serializers.EmployeeSerializer,
)
class EmployeeDetailAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.EmployeeDetailService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Сотрудники"],
    summary="Создать сотрудника",
    description=(
        "Создаёт сотрудника с логином и паролем. `username` должен быть "
        "уникальным, пароль — минимум 6 символов и хранится в захэшированном виде."
    ),
    responses=serializers.EmployeeSerializer,
)
class EmployeeCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.EmployeeCreateSerializer
    service_class = services.EmployeeCreateService


@extend_schema(
    tags=["Сотрудники"],
    summary="Обновить сотрудника",
    description=(
        "Частично обновляет сотрудника по `pk` — данные, роль, права (actions) "
        "и активность. Если передан `password`, он перезаписывается новым."
    ),
    responses=serializers.EmployeeSerializer,
)
class EmployeeUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.EmployeeUpdateSerializer
    service_class = services.EmployeeUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Сотрудники"],
    summary="Удалить сотрудника",
    description=(
        "Мягко удаляет сотрудника по `pk` и снимает `is_active`, ответ "
        "`{'success': true}`. Себя удалить нельзя."
    ),
)
class EmployeeDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.EmployeeDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
