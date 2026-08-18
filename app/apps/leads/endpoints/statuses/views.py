from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Лиды"],
    summary="Список статусов",
    description=(
        "Возвращает список статусов с количеством неудалённых лидов в каждом "
        "(`leads_count`). По умолчанию возвращаются **все** статусы, включая "
        "удалённые — фильтрацией управляет фронтенд через `is_deleted`."
    ),
    parameters=[
        OpenApiParameter(
            "is_deleted",
            bool,
            description="`false` — только неудалённые, `true` — только удалённые. Без параметра возвращаются все.",
        ),
    ],
    responses=serializers.StatusSerializer(many=True),
)
class StatusListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.StatusListService
    pagination_class = None


@extend_schema(
    tags=["Лиды"],
    summary="Создать статус",
    description=(
        "Создаёт статус. Автором записывается текущий пользователь, "
        "`code` всегда `manual` — остальные коды создаются только "
        "автоматически вместе с воронкой."
    ),
    responses=serializers.StatusSerializer,
)
class StatusCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.StatusCreateSerializer
    service_class = services.StatusCreateService


@extend_schema(
    tags=["Лиды"],
    summary="Обновить статус",
    description="Частично обновляет воронку, название или цвет статуса по `pk`. `code` не изменяется.",
    responses=serializers.StatusSerializer,
)
class StatusUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.StatusUpdateSerializer
    service_class = services.StatusUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Удалить статус",
    description="Мягко удаляет статус по `pk`, ответ `{'success': true}`.",
)
class StatusDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.StatusDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
