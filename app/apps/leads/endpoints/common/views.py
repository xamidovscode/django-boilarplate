from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Лиды"],
    summary="Комментарии лида",
    description=(
        "Возвращает комментарии (заметки админов) **одного** лида — параметр "
        "`lead` обязателен. По умолчанию возвращаются все комментарии, включая "
        "удалённые — фильтрацией управляет фронтенд через `is_deleted`."
    ),
    parameters=[
        OpenApiParameter("lead", int, required=True, description="ID лида"),
        OpenApiParameter(
            "is_deleted",
            bool,
            description="`false` — только неудалённые, `true` — только удалённые. Без параметра возвращаются все.",
        ),
    ],
    responses=serializers.CommentSerializer(many=True),
)
class CommentListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.CommentListService


@extend_schema(
    tags=["Лиды"],
    summary="Детали комментария",
    description="Возвращает комментарий лида по `pk`.",
    responses=serializers.CommentSerializer,
)
class CommentDetailAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.CommentDetailService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Создать комментарий",
    description=(
        "Создаёт комментарий к лиду. Автором записывается текущий пользователь."
    ),
    responses=serializers.CommentSerializer,
)
class CommentCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.CommentCreateSerializer
    service_class = services.CommentCreateService


@extend_schema(
    tags=["Лиды"],
    summary="Обновить комментарий",
    description="Частично обновляет текст комментария по `pk`. Лид не меняется.",
    responses=serializers.CommentSerializer,
)
class CommentUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.CommentUpdateSerializer
    service_class = services.CommentUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Лиды"],
    summary="Удалить комментарий",
    description="Мягко удаляет комментарий по `pk`, ответ `{'success': true}`.",
)
class CommentDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.CommentDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
