from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from . import serializers, services


@extend_schema(
    tags=["Настройки страниц"],
    summary="Настройки страниц текущего пользователя",
    description=(
        "Возвращает настройки страниц **только текущего пользователя** — автор "
        "берётся из запроса, чужие настройки недоступны. Можно сузить выборку "
        "по конкретной странице через `page`. Без пагинации."
    ),
    parameters=[
        OpenApiParameter("page", str, description="Ключ страницы, например `leads`"),
    ],
    responses=serializers.PageSettingSerializer(many=True),
)
class PageSettingListAPIView(ServiceView):
    http_method_names = ["get"]
    pagination_class = None
    service_class = services.PageSettingListService


@extend_schema(
    tags=["Настройки страниц"],
    summary="Сохранить настройки страницы",
    description=(
        "Сохраняет настройки страницы для текущего пользователя: если запись "
        "для этой страницы уже есть — она обновляется, иначе создаётся новая. "
        "Автор всегда берётся из запроса."
    ),
    responses=serializers.PageSettingSerializer,
)
class PageSettingSaveAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.PageSettingSaveSerializer
    service_class = services.PageSettingSaveService
