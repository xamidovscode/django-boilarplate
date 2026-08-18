from typing import Any

from utils.service_view import BaseService

from apps.common import models
from . import serializers


class PageSettingBaseService(BaseService):
    return_result_directly = True

    def get_queryset(self):
        return models.PageSetting.objects.filter(author=self.user)


class PageSettingListService(PageSettingBaseService):

    def get_queryset(self):
        queryset = super().get_queryset()
        page = self.request.query_params.get("page")
        if page:
            queryset = queryset.filter(page=page)
        return queryset

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.PageSettingSerializer(self.get_queryset(), many=True).data


class PageSettingSaveService(PageSettingBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = serializer.validated_data
        obj, created = models.PageSetting.objects.update_or_create(
            page=data["page"],
            author=self.user,
            defaults={"json": data.get("json", {})},
        )
        self.logger.info(
            "Page setting %s: id=%s, page=%s, user=%s",
            "yaratildi" if created else "yangilandi",
            obj.pk,
            obj.page,
            self.user,
        )
        return serializers.PageSettingSerializer(obj).data
