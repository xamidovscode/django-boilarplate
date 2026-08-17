from rest_framework import serializers

from apps.leads import models


class StatusSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True)

    class Meta:
        model = models.Status
        fields = (
            "id",
            "name",
            "code",
            "color",
            "author",
            "author_name",
            "created_at",
            "updated_at",
        )


class StatusCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Status
        fields = (
            "name",
            "code",
            "color",
        )
        extra_kwargs = {
            "code": {"required": False},
            "color": {"required": False},
        }


class StatusUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Status
        fields = (
            "name",
            "code",
            "color",
        )
        extra_kwargs = {
            "name": {"required": False},
            "code": {"required": False},
            "color": {"required": False},
        }
