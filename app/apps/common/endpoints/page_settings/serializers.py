from rest_framework import serializers

from apps.common import models


class PageSettingSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.PageSetting
        fields = (
            "id",
            "page",
            "json",
            "author",
        )


class PageSettingSaveSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.PageSetting
        fields = (
            "page",
            "json",
        )
        extra_kwargs = {
            "json": {"required": False},
        }
