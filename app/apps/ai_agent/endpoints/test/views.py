from drf_spectacular.utils import extend_schema
from rest_framework.permissions import AllowAny

from utils.service_view import ServiceView

from . import services


@extend_schema(
    tags=["AI Agent"],
    summary="Тестовый эндпоинт",
    description=(
        "Простой GET для проверки доступности API извне. "
        "Авторизация не требуется, всегда возвращает `{\"success\": true}`."
    ),
)
class TestAPIView(ServiceView):
    http_method_names = ["get"]
    permission_classes = [AllowAny]
    authentication_classes = []
    service_class = services.TestService
