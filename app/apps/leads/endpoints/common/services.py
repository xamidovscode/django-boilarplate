from typing import Any

from utils.filters import filter_by_is_deleted
from utils.service_view import BaseService

from apps.leads import models
from . import serializers


class CommentBaseService(BaseService):

    def get_queryset(self):
        queryset = models.Comment.objects.select_related("author", "lead")
        return filter_by_is_deleted(queryset, self.request.query_params)

    def get_object(self) -> models.Comment:
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha izoh topilmadi.")
        return obj


class CommentListService(CommentBaseService):
    return_result_directly = True

    def get_queryset(self):
        return super().get_queryset().filter(lead_id=self.get_lead_id())

    def get_lead_id(self) -> int:
        raw = self.request.query_params.get("lead")
        if not raw:
            raise self.error("`lead` parametri majburiy: izohlar lid bo'yicha olinadi.")
        try:
            return int(raw)
        except (TypeError, ValueError):
            raise self.error(f"`lead` butun son bo'lishi kerak, `{raw}` emas.")

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.CommentSerializer(self.get_queryset(), many=True).data


class CommentDetailService(CommentBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.CommentSerializer(self.get_object()).data


class CommentCreateService(CommentBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = serializer.validated_data
        comment = models.Comment.objects.create(
            author=self.user,
            **data,
        )
        self.logger.info("Izoh yaratildi: id=%s, user=%s", comment.pk, self.user)
        return serializers.CommentSerializer(comment).data


class CommentUpdateService(CommentBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        comment = self.get_object()
        data = serializer.validated_data
        for field, value in data.items():
            setattr(comment, field, value)
        if data:
            comment.save(update_fields=[*data.keys(), "updated_at"])
        self.logger.info("Izoh yangilandi: id=%s", comment.pk)
        return serializers.CommentSerializer(comment).data


class CommentDeleteService(CommentBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        comment = self.get_object()
        comment.delete()
        self.logger.info("Izoh o'chirildi: id=%s", comment.pk)
