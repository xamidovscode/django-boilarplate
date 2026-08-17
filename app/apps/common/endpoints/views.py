from drf_spectacular.utils import extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Примеры"],
    summary="Список примеров",
    description="GET-запрос через ServiceView + BaseService. Сериализатор не требуется.",
    responses=serializers.ExampleSerializer(many=True),
)
class ExampleListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.ExampleListService


@extend_schema(
    tags=["Примеры"],
    summary="Создать пример",
    description="POST-запрос: сериализатор валидируется, затем выполняется `handle()` сервиса.",
    responses=serializers.ExampleSerializer,
)
class ExampleCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.ExampleCreateSerializer
    service_class = services.ExampleCreateService


@extend_schema(
    tags=["Примеры"],
    summary="Обновить пример",
    description="PATCH-запрос: `pk` передаётся в сервис через `get_service_params()`.",
    responses=serializers.ExampleSerializer,
)
class ExampleUpdateAPIView(ServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.ExampleUpdateSerializer
    service_class = services.ExampleUpdateService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Примеры"],
    summary="Удалить пример",
    description="DELETE-запрос: сериализатора нет, сервис возвращает `{'success': true}`.",
)
class ExampleDeleteAPIView(ServiceView):
    http_method_names = ["delete"]
    service_class = services.ExampleDeleteService

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
