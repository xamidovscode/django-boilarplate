from drf_spectacular.utils import OpenApiParameter, extend_schema

from utils.service_view import ServiceView

from . import serializers, services

IS_DELETED_PARAM = OpenApiParameter(
    "is_deleted",
    bool,
    description="`false` — только неудалённые, `true` — только удалённые. Без параметра возвращаются все.",
)


class PkServiceView(ServiceView):

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}


@extend_schema(
    tags=["Настройки школы"],
    summary="Список учебных годов",
    description=(
        "Возвращает учебные годы. По умолчанию возвращаются **все** записи, "
        "включая удалённые — фильтрацией управляет фронтенд через `is_deleted`."
    ),
    parameters=[IS_DELETED_PARAM],
    responses=serializers.AcademicYearSerializer(many=True),
)
class AcademicYearListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.AcademicYearListService


@extend_schema(
    tags=["Настройки школы"],
    summary="Детали учебного года",
    description="Возвращает учебный год по `pk`.",
    responses=serializers.AcademicYearSerializer,
)
class AcademicYearDetailAPIView(PkServiceView):
    http_method_names = ["get"]
    service_class = services.AcademicYearDetailService


@extend_schema(
    tags=["Настройки школы"],
    summary="Создать учебный год",
    description=(
        "Создаёт учебный год. Если передан `current_year: true`, флаг текущего "
        "года снимается со всех остальных записей."
    ),
    responses=serializers.AcademicYearSerializer,
)
class AcademicYearCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.AcademicYearCreateSerializer
    service_class = services.AcademicYearCreateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Обновить учебный год",
    description=(
        "Частично обновляет учебный год по `pk`. При `current_year: true` флаг "
        "снимается с остальных записей."
    ),
    responses=serializers.AcademicYearSerializer,
)
class AcademicYearUpdateAPIView(PkServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.AcademicYearUpdateSerializer
    service_class = services.AcademicYearUpdateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Удалить учебный год",
    description="Мягко удаляет учебный год по `pk`, ответ `{'success': true}`.",
)
class AcademicYearDeleteAPIView(PkServiceView):
    http_method_names = ["delete"]
    service_class = services.AcademicYearDeleteService


@extend_schema(
    tags=["Настройки школы"],
    summary="Список смен",
    description=(
        "Возвращает смены. Можно отфильтровать по учебному году. По умолчанию "
        "возвращаются все записи, включая удалённые."
    ),
    parameters=[
        IS_DELETED_PARAM,
        OpenApiParameter("academic_year", int, description="ID учебного года"),
    ],
    responses=serializers.ShiftSerializer(many=True),
)
class ShiftListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.ShiftListService


@extend_schema(
    tags=["Настройки школы"],
    summary="Детали смены",
    description="Возвращает смену по `pk`.",
    responses=serializers.ShiftSerializer,
)
class ShiftDetailAPIView(PkServiceView):
    http_method_names = ["get"]
    service_class = services.ShiftDetailService


@extend_schema(
    tags=["Настройки школы"],
    summary="Создать смену",
    description="Создаёт смену внутри учебного года: название, время начала и окончания.",
    responses=serializers.ShiftSerializer,
)
class ShiftCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.ShiftCreateSerializer
    service_class = services.ShiftCreateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Обновить смену",
    description="Частично обновляет смену по `pk`.",
    responses=serializers.ShiftSerializer,
)
class ShiftUpdateAPIView(PkServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.ShiftUpdateSerializer
    service_class = services.ShiftUpdateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Удалить смену",
    description="Мягко удаляет смену по `pk`, ответ `{'success': true}`.",
)
class ShiftDeleteAPIView(PkServiceView):
    http_method_names = ["delete"]
    service_class = services.ShiftDeleteService


@extend_schema(
    tags=["Настройки школы"],
    summary="Список типов классов",
    description="Возвращает типы классов. По умолчанию возвращаются все записи, включая удалённые.",
    parameters=[IS_DELETED_PARAM],
    responses=serializers.ClassTypeSerializer(many=True),
)
class ClassTypeListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.ClassTypeListService


@extend_schema(
    tags=["Настройки школы"],
    summary="Детали типа класса",
    description="Возвращает тип класса по `pk`.",
    responses=serializers.ClassTypeSerializer,
)
class ClassTypeDetailAPIView(PkServiceView):
    http_method_names = ["get"]
    service_class = services.ClassTypeDetailService


@extend_schema(
    tags=["Настройки школы"],
    summary="Создать тип класса",
    description="Создаёт тип класса с названием и описанием.",
    responses=serializers.ClassTypeSerializer,
)
class ClassTypeCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.ClassTypeCreateSerializer
    service_class = services.ClassTypeCreateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Обновить тип класса",
    description="Частично обновляет тип класса по `pk`.",
    responses=serializers.ClassTypeSerializer,
)
class ClassTypeUpdateAPIView(PkServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.ClassTypeUpdateSerializer
    service_class = services.ClassTypeUpdateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Удалить тип класса",
    description="Мягко удаляет тип класса по `pk`, ответ `{'success': true}`.",
)
class ClassTypeDeleteAPIView(PkServiceView):
    http_method_names = ["delete"]
    service_class = services.ClassTypeDeleteService


@extend_schema(
    tags=["Настройки школы"],
    summary="Список языков обучения",
    description="Возвращает языки обучения. По умолчанию возвращаются все записи, включая удалённые.",
    parameters=[IS_DELETED_PARAM],
    responses=serializers.InstructionLanguageSerializer(many=True),
)
class InstructionLanguageListAPIView(ServiceView):
    http_method_names = ["get"]
    service_class = services.InstructionLanguageListService


@extend_schema(
    tags=["Настройки школы"],
    summary="Детали языка обучения",
    description="Возвращает язык обучения по `pk`.",
    responses=serializers.InstructionLanguageSerializer,
)
class InstructionLanguageDetailAPIView(PkServiceView):
    http_method_names = ["get"]
    service_class = services.InstructionLanguageDetailService


@extend_schema(
    tags=["Настройки школы"],
    summary="Создать язык обучения",
    description="Создаёт язык обучения.",
    responses=serializers.InstructionLanguageSerializer,
)
class InstructionLanguageCreateAPIView(ServiceView):
    http_method_names = ["post"]
    serializer_class = serializers.InstructionLanguageCreateSerializer
    service_class = services.InstructionLanguageCreateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Обновить язык обучения",
    description="Частично обновляет язык обучения по `pk`.",
    responses=serializers.InstructionLanguageSerializer,
)
class InstructionLanguageUpdateAPIView(PkServiceView):
    http_method_names = ["patch"]
    serializer_class = serializers.InstructionLanguageUpdateSerializer
    service_class = services.InstructionLanguageUpdateService


@extend_schema(
    tags=["Настройки школы"],
    summary="Удалить язык обучения",
    description="Мягко удаляет язык обучения по `pk`, ответ `{'success': true}`.",
)
class InstructionLanguageDeleteAPIView(PkServiceView):
    http_method_names = ["delete"]
    service_class = services.InstructionLanguageDeleteService
