from typing import Any

from utils.filters import filter_by_is_deleted
from utils.service_view import BaseService

from apps.school import models
from . import serializers


class SchoolBaseService(BaseService):
    model = None
    serializer_class = None
    select_related = ()
    object_name = "yozuv"

    def get_queryset(self):
        queryset = self.model.objects.all()
        if self.select_related:
            queryset = queryset.select_related(*self.select_related)
        return filter_by_is_deleted(queryset, self.request.query_params)

    def get_object(self):
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha {self.object_name} topilmadi.")
        return obj

    def serialize(self, instance, many=False) -> Any:
        return self.serializer_class(instance, many=many).data


class ListServiceMixin:
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return self.paginate(self.get_queryset(), self.serializer_class)


class DetailServiceMixin:
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return self.serialize(self.get_object())


class CreateServiceMixin:
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        obj = self.perform_create(dict(serializer.validated_data))
        self.logger.info(
            "%s yaratildi: id=%s, user=%s", self.object_name, obj.pk, self.user
        )
        return self.serialize(obj)

    def perform_create(self, data: dict):
        return self.model.objects.create(**data)


class UpdateServiceMixin:
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        obj = self.get_object()
        data = dict(serializer.validated_data)
        obj = self.perform_update(obj, data)
        self.logger.info("%s yangilandi: id=%s", self.object_name, obj.pk)
        return self.serialize(obj)

    def perform_update(self, obj, data: dict):
        for field, value in data.items():
            setattr(obj, field, value)
        if data:
            obj.save(update_fields=[*data.keys(), "updated_at"])
        return obj


class DeleteServiceMixin:

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        obj = self.get_object()
        obj.delete()
        self.logger.info("%s o'chirildi: id=%s", self.object_name, obj.pk)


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
