from typing import Any

from drf_spectacular.utils import OpenApiParameter

from utils.filters import filter_by_is_deleted
from utils.service_view import BaseService, ServiceView

IS_DELETED_PARAM = OpenApiParameter(
    "is_deleted",
    bool,
    description="`false` — только неудалённые, `true` — только удалённые. Без параметра возвращаются все.",
)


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


class PkServiceView(ServiceView):

    def get_service_params(self):
        return {**super().get_service_params(), "pk": self.kwargs["pk"]}
