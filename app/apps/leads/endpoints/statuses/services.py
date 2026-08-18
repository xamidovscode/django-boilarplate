from typing import Any

from django.db.models import Count, Q

from utils.filters import filter_by_is_deleted
from utils.service_view import BaseService

from apps.leads import models
from . import serializers


class StatusBaseService(BaseService):

    def get_queryset(self):
        queryset = models.Status.objects.select_related("author", "pipeline")
        return filter_by_is_deleted(queryset, self.request.query_params)

    def get_object(self) -> models.Status:
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha status topilmadi.")
        return obj


class StatusListService(StatusBaseService):
    return_result_directly = True

    def get_queryset(self):
        return super().get_queryset().annotate(
            leads_count=Count(
                "leads",
                filter=Q(leads__is_deleted=False),
                distinct=True,
            )
        ).order_by("id")

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return self.paginate(self.get_queryset(), serializers.StatusSerializer)


class StatusCreateService(StatusBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = serializer.validated_data
        status = models.Status.objects.create(
            author=self.user,
            code=models.Status.Code.MANUAL,
            **data,
        )
        self.logger.info("Status yaratildi: id=%s, user=%s", status.pk, self.user)
        return serializers.StatusSerializer(status).data


class StatusUpdateService(StatusBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        status = self.get_object()
        data = serializer.validated_data
        for field, value in data.items():
            setattr(status, field, value)
        if data:
            status.save(update_fields=[*data.keys(), "updated_at"])
        self.logger.info("Status yangilandi: id=%s", status.pk)
        return serializers.StatusSerializer(status).data


class StatusDeleteService(StatusBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        status = self.get_object()
        status.delete()
        self.logger.info("Status o'chirildi: id=%s", status.pk)
