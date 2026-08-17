from drf_spectacular.utils import extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Лиды"],
    summary="Список воронок",
    description="Возвращает список всех неудалённых воронок (pipeline).",
    responses=serializers.PipelineSerializer(many=True),
)
class PipelineListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.PipelineListService


@extend_schema(
    tags=["Лиды"],
    summary="Детали воронки",
    description=(
        "Возвращает воронку по `pk` с подробной информацией об авторе "
        "(включая его роль) и списком статусов этой воронки."
    ),
    responses=serializers.PipelineDetailSerializer,
)
class PipelineDetailAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.PipelineDetailService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Создать воронку",
    description=(
        "Создаёт воронку. Автором записывается текущий пользователь. "
        "Вместе с воронкой создаются статусы по умолчанию: "
        "`pending` — «Yangi lidlar», `manual` — «Bog'lanildi», "
        "`success` — «Muvaffaqiyatli yakunlangan», `loosed` — «Yoqotilgan»."
    ),
    responses=serializers.PipelineDetailSerializer,
)
class PipelineCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.PipelineCreateSerializer
    service_class = services.PipelineCreateService


@extend_schema(
    tags=["Лиды"],
    summary="Обновить воронку",
    description="Частично обновляет название или порядок воронки по `pk`.",
    responses=serializers.PipelineSerializer,
)
class PipelineUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.PipelineUpdateSerializer
    service_class = services.PipelineUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Удалить воронку",
    description="Мягко удаляет воронку по `pk`, ответ `{'success': true}`.",
)
class PipelineDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.PipelineDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
