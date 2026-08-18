from apps.school import models
from apps.school.endpoints.base import (
    CreateServiceMixin,
    DeleteServiceMixin,
    DetailServiceMixin,
    ListServiceMixin,
    SchoolBaseService,
    UpdateServiceMixin,
)
from . import serializers


class AcademicYearBaseService(SchoolBaseService):
    model = models.AcademicYear
    serializer_class = serializers.AcademicYearSerializer
    object_name = "o'quv yili"

    def reset_current_year(self, exclude_pk=None) -> None:
        queryset = self.model.objects.filter(current_year=True)
        if exclude_pk is not None:
            queryset = queryset.exclude(pk=exclude_pk)
        queryset.update(current_year=False)


class AcademicYearListService(ListServiceMixin, AcademicYearBaseService):
    pass


class AcademicYearDetailService(DetailServiceMixin, AcademicYearBaseService):
    pass


class AcademicYearCreateService(CreateServiceMixin, AcademicYearBaseService):

    def perform_create(self, data: dict):
        if data.get("current_year"):
            self.reset_current_year()
        return super().perform_create(data)


class AcademicYearUpdateService(UpdateServiceMixin, AcademicYearBaseService):

    def perform_update(self, obj, data: dict):
        if data.get("current_year"):
            self.reset_current_year(exclude_pk=obj.pk)
        return super().perform_update(obj, data)


class AcademicYearDeleteService(DeleteServiceMixin, AcademicYearBaseService):
    pass


class ShiftBaseService(SchoolBaseService):
    model = models.Shift
    serializer_class = serializers.ShiftSerializer
    select_related = ("academic_year",)
    object_name = "smena"


class ShiftListService(ListServiceMixin, ShiftBaseService):

    def get_queryset(self):
        queryset = super().get_queryset()
        academic_year = self.request.query_params.get("academic_year")
        if academic_year:
            queryset = queryset.filter(academic_year_id=academic_year)
        return queryset


class ShiftDetailService(DetailServiceMixin, ShiftBaseService):
    pass


class ShiftCreateService(CreateServiceMixin, ShiftBaseService):
    pass


class ShiftUpdateService(UpdateServiceMixin, ShiftBaseService):
    pass


class ShiftDeleteService(DeleteServiceMixin, ShiftBaseService):
    pass


class ClassTypeBaseService(SchoolBaseService):
    model = models.ClassType
    serializer_class = serializers.ClassTypeSerializer
    object_name = "sinf turi"


class ClassTypeListService(ListServiceMixin, ClassTypeBaseService):
    pass


class ClassTypeDetailService(DetailServiceMixin, ClassTypeBaseService):
    pass


class ClassTypeCreateService(CreateServiceMixin, ClassTypeBaseService):
    pass


class ClassTypeUpdateService(UpdateServiceMixin, ClassTypeBaseService):
    pass


class ClassTypeDeleteService(DeleteServiceMixin, ClassTypeBaseService):
    pass


class InstructionLanguageBaseService(SchoolBaseService):
    model = models.InstructionLanguage
    serializer_class = serializers.InstructionLanguageSerializer
    object_name = "ta'lim tili"


class InstructionLanguageListService(ListServiceMixin, InstructionLanguageBaseService):
    pass


class InstructionLanguageDetailService(DetailServiceMixin, InstructionLanguageBaseService):
    pass


class InstructionLanguageCreateService(CreateServiceMixin, InstructionLanguageBaseService):
    pass


class InstructionLanguageUpdateService(UpdateServiceMixin, InstructionLanguageBaseService):
    pass


class InstructionLanguageDeleteService(DeleteServiceMixin, InstructionLanguageBaseService):
    pass
