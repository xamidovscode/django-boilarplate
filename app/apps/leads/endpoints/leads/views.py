from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from apps.leads import models
from . import serializers, services


@extend_schema(
    tags=["Лиды"],
    summary="Список лидов",
    description=(
        "Возвращает список лидов. По умолчанию возвращаются **все** лиды, включая "
        "удалённые — фильтрацией управляет фронтенд через параметр `is_deleted`. "
        "Поддерживает фильтры по воронке, статусу, ответственному и источнику, "
        "а также поиск по ФИО (`search`)."
    ),
    parameters=[
        OpenApiParameter(
            "is_deleted",
            bool,
            description="`false` — только неудалённые, `true` — только удалённые. Без параметра возвращаются все.",
        ),
        OpenApiParameter("pipeline", int, description="ID воронки"),
        OpenApiParameter("status", int, description="ID статуса"),
        OpenApiParameter("responsible", int, description="ID ответственного пользователя"),
        OpenApiParameter(
            "source",
            str,
            enum=models.Lead.Source.values,
            description="Источник лида",
        ),
        OpenApiParameter("search", str, description="Поиск по ФИО лида"),
    ],
    responses=serializers.LeadSerializer(many=True),
)
class LeadListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.LeadListService


@extend_schema(
    tags=["Лиды"],
    summary="Детали лида",
    description=(
        "Возвращает лида по `pk` с вложенными данными воронки, статуса, "
        "ответственного, автора и списком дополнительных контактов "
        "(`extra_contacts`, включая удалённые — с флагом `is_deleted`)."
    ),
    responses=serializers.LeadDetailSerializer,
)
class LeadDetailAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.LeadDetailService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Создать лида",
    description=(
        "Создаёт лида. Автором записывается текущий пользователь. "
        "Если `status` не передан, берётся статус `pending` указанной воронки. "
        "Статус обязан принадлежать этой же воронке. "
        "В `extra_contacts` можно сразу передать список дополнительных контактов "
        "(`type`, `value`, `full_name`, `comment`, `order`) — поле необязательное."
    ),
    responses=serializers.LeadDetailSerializer,
)
class LeadCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.LeadCreateSerializer
    service_class = services.LeadCreateService


@extend_schema(
    tags=["Лиды"],
    summary="Обновить лида",
    description=(
        "Частично обновляет лида по `pk` — в том числе перемещение по статусам "
        "и воронкам. Новый статус обязан принадлежать воронке лида.\n\n"
        "Дополнительные контакты передаются в `extra_contacts` (по желанию): "
        "элемент с `id` — редактирование существующего контакта, без `id` — "
        "создание нового, `is_deleted: true` — мягкое удаление, `is_deleted: false` — "
        "восстановление. Контакты, не попавшие в список, остаются без изменений."
    ),
    responses=serializers.LeadDetailSerializer,
)
class LeadUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.LeadUpdateSerializer
    service_class = services.LeadUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Удалить лида",
    description="Мягко удаляет лида по `pk`, ответ `{'success': true}`.",
)
class LeadDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.LeadDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
