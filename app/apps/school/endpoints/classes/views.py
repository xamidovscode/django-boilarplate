from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from apps.school.endpoints.base import IS_DELETED_PARAM, PkServiceView
from . import serializers, services


@extend_schema(
    tags=["Настройки школы"],
    summary="Список классов",
    description=(
        "Возвращает классы с учебным годом, типом, языком обучения, сменой и "
        "классным руководителем. Поддерживает фильтры и поиск по названию. "
        "По умолчанию возвращаются все записи, включая удалённые."
    ),
    parameters=[
        IS_DELETED_PARAM,
        OpenApiParameter("academic_year", int, description="ID учебного года"),
        OpenApiParameter("class_type", int, description="ID типа класса"),
        OpenApiParameter("instruction_language", int, description="ID языка обучения"),
        OpenApiParameter("shift", int, description="ID смены"),
        OpenApiParameter("teacher", int, description="ID классного руководителя"),
        OpenApiParameter("search", str, description="Поиск по названию класса"),
    ],
    responses=serializers.ClassSerializer(many=True),
)
class ClassListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.ClassListService


@extend_schema(
    tags=["Настройки школы"],
    summary="Детали класса",
    description="Возвращает класс по `pk`.",
    responses=serializers.ClassSerializer,
)
class ClassDetailAPIView(PkServiceView):
    http_method_names = ["get"]
    service_class = services.ClassDetailService


@extend_schema(
    tags=["Настройки школы"],
    summary="Создать класс",
    description=(
        "Создаёт класс. Учебный год, тип, язык обучения и смена обязательны, "
        "классный руководитель — опционален."
    ),
    responses=serializers.ClassSerializer,
)
class ClassCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.ClassCreateSerializer
    service_class = services.ClassCreateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Обновить класс",
    description="Частично обновляет класс по `pk`.",
    responses=serializers.ClassSerializer,
)
class ClassUpdateAPIView(PkServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.ClassUpdateSerializer
    service_class = services.ClassUpdateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Удалить класс",
    description="Мягко удаляет класс по `pk`, ответ `{'success': true}`.",
)
class ClassDeleteAPIView(PkServiceView):
    http_method_names = ["delete"]
    service_class = services.ClassDeleteService
