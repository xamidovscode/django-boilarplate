from typing import Any

from django.db import transaction
from django.db.models import Prefetch

from utils.service_view import BaseService

from apps.leads import models
from . import serializers


class PipelineBaseService(BaseService):

    def get_queryset(self):
        return models.Pipeline.objects.filter(is_deleted=False).select_related("author")

    def get_object(self) -> models.Pipeline:
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha pipeline topilmadi.")
        return obj


class PipelineListService(PipelineBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.PipelineSerializer(self.get_queryset(), many=True).data


class PipelineDetailService(PipelineBaseService):
    return_result_directly = True

    def get_queryset(self):
        return super().get_queryset().select_related("author__role").prefetch_related(
            Prefetch(
                "statuses",
                queryset=models.Status.objects.filter(is_deleted=False),
            )
        )

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.PipelineDetailSerializer(self.get_object()).data


class PipelineCreateService(PipelineBaseService):
    return_result_directly = True

    @transaction.atomic
    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = serializer.validated_data
        pipeline = models.Pipeline.objects.create(author=self.user, **data)
        self.create_default_statuses(pipeline)
        self.logger.info("Pipeline yaratildi: id=%s, user=%s", pipeline.pk, self.user)
        return serializers.PipelineDetailSerializer(pipeline).data

    def create_default_statuses(self, pipeline: models.Pipeline) -> None:
        models.Status.objects.bulk_create(
            [
                models.Status(
                    pipeline=pipeline,
                    author=self.user,
                    code=code,
                    name=name,
                )
                for code, name in models.Status.DEFAULTS
            ]
        )


class PipelineUpdateService(PipelineBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        pipeline = self.get_object()
        data = serializer.validated_data
        for field, value in data.items():
            setattr(pipeline, field, value)
        if data:
            pipeline.save(update_fields=[*data.keys(), "updated_at"])
        self.logger.info("Pipeline yangilandi: id=%s", pipeline.pk)
        return serializers.PipelineSerializer(pipeline).data


class PipelineDeleteService(PipelineBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        pipeline = self.get_object()
        pipeline.delete()
        self.logger.info("Pipeline o'chirildi: id=%s", pipeline.pk)
